import io, os, tempfile ,hmac
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
from cryptography.exceptions import InvalidTag
from encryption.encrypt import encrypt_file
from encryption.decrypt import decrypt_file
from database.models import db, FileOperation

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB limit
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///history.db"
db.init_app(app)
with app.app_context():
    db.create_all()

def save_history(action, name, out_name, size, status):
    encrypted = out_name if action == "encrypt" else name
    original = name if action == "encrypt" else out_name
    db.session.add(FileOperation(
        original_filename=original, encrypted_filename=encrypted,
        operation_type=action, file_size=size, operation_status=status))
    db.session.commit()

@app.route("/history")
def history():
    admin = os.environ.get("ADMIN_PASSWORD")   # secret kept on the server
    auth = request.authorization
    if not admin or not auth or not hmac.compare_digest(
            (auth.password or "").encode(), admin.encode()):
        return Response("Login required", 401,
                        {"WWW-Authenticate": 'Basic realm="History"'})
    rows = FileOperation.query.order_by(FileOperation.id.desc()).all()
    return render_template("history.html", rows=rows)

@app.route("/")
def home():
    return render_template("index.html", action="encrypt")

@app.route("/<any(encrypt, decrypt):action>", methods=["GET", "POST"])
def process(action):
    error = None
    if request.method == "POST":
        file = request.files.get("file")
        password = request.form.get("password", "")
        if not file or not file.filename or not password:
            error = "Choose a file and enter a password."
        else:
            name = secure_filename(file.filename) or "file"
            out_name = name + ".enc" if action == "encrypt" else name.removesuffix(".enc")
            work = encrypt_file if action == "encrypt" else decrypt_file
            with tempfile.TemporaryDirectory() as folder:  # auto-deleted
                source = os.path.join(folder, "input")
                target = os.path.join(folder, "output")
                file.save(source)
                size = os.path.getsize(source)
                try:
                    work(source, target, password)
                    with open(target, "rb") as f:
                        result = io.BytesIO(f.read())
                    save_history(action, name, out_name, size, "Success")
                    return send_file(result, as_attachment=True, download_name=out_name)
                except (InvalidTag, ValueError):
                    error = "Wrong password or invalid file."
                    save_history(action, name, out_name, size, "Failed")
    return render_template("index.html", action=action, error=error)

if __name__ == "__main__":
    app.run(debug=True)
