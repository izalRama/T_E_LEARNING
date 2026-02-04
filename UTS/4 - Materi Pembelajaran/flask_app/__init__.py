# from flask import Flask, render_template, redirect, url_for

# def create_app():
#     app = Flask(__name__)
#     app.config['SECRET_KEY'] = 'mysecretkey'
    
    
#     @app.route("/")
#     def index():
#         return render_template("pages/guests/index.html")
    
#     from .routes import guest_bp, user_bp
    
#     app.register_blueprint(guest_bp)
#     app.register_blueprint(user_bp)
    
#     return app

from flask import Flask
import os

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "mysecretkey"

    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config["UPLOAD_FOLDER_MATERI"] = os.path.join(BASE_DIR, "uploads", "materi")
    app.config["UPLOAD_FOLDER_TUGAS"] = os.path.join(BASE_DIR, "uploads", "tugas")

    os.makedirs(app.config["UPLOAD_FOLDER_MATERI"], exist_ok=True)
    os.makedirs(app.config["UPLOAD_FOLDER_TUGAS"], exist_ok=True)

    
    from .routes import matakuliah_bp, dosen_bp, mahasiswa_bp, kelas_bp, tugas_bp, main_bp, materi_bp, penilaian_akhir_bp, auth_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(matakuliah_bp)
    app.register_blueprint(dosen_bp)
    app.register_blueprint(mahasiswa_bp)
    app.register_blueprint(kelas_bp)
    app.register_blueprint(tugas_bp)
    app.register_blueprint(materi_bp)
    app.register_blueprint(penilaian_akhir_bp)
    app.register_blueprint(auth_bp)
    return app