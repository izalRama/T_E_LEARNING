from flask import Blueprint, render_template, request, url_for, redirect, flash, session

from auth.application.use_cases import LoginUserUseCase, RegisterUserUseCase, CheckUserUseCase
from auth.infrastructure.sqlite_db.repositories import UserRepositorySQLite, UserAccountRepositorySQLite, BiodataRepositorySQLite
from auth.infrastructure.services import PasswordService, IdGeneratorService

from auth.infrastructure.uuid.id_services import UuidGeneratorService
from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from auth.application.use_case_baru import (CheckUserAccountUseCase,
    DaftarRegistrasiUserAccountUseCase, DetailBiodataByUserIdUseCase, DetailDataUseCase,
    LoginUserAccountUseCase, TambahBiodataUseCase, TambahUserAccountUseCase, UpdateBiodataUseCase,
    UpdatePasswordUserAccountUseCase, UpdateStatusUserAccountUseCase, UpdateUserAccountUseCase,
    UpdateUsernameUserAccountUseCase)
from ..dto import UserRegisterRequestDTO, UserLoginRequestDTO, UserAccountLoginRequestDTO, UserAccountRegisterRequestDTO

users_db = get_connection_users()

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

# @auth_bp.route("/register", methods=["GET", "POST"])
# def register():
#     if "user_id" in session:
#         user_repository = UserRepositorySQLite()
#         cek_user_use_case = CheckUserUseCase(user_repository=user_repository)
#         hasil = cek_user_use_case.execute(session["user_id"])
#         if not hasil.is_success:
#             return redirect(url_for("auth.login"))
#         return redirect(url_for("auth.dashboard"))
    
#     context = {}
    
#     if request.method == "POST":
#         form_data = UserRegisterRequestDTO(**request.form)
#         user = form_data.model_dump()
#         user_repository = UserRepositorySQLite()
#         id_service = IdGeneratorService()
#         password_service = PasswordService()
#         register_user_use_case = RegisterUserUseCase(user_repository, id_service, password_service)
#         hasil = register_user_use_case.execute(**user)
#         if hasil.is_success:
#             flash("User berhasil didaftarkan", "success")
#             return redirect(url_for("auth.login"))
#         else:
#             flash("User gagal didaftarkan", "error")
#             return redirect(url_for("auth.register"))

#     return render_template("pages/auth/register.html", **context)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    # Mengecek apakah pengguna sudah login
    if "user_id" in session:
        user_account_repository = UserAccountRepositorySQLite(users_db)
        cek_user_use_case = CheckUserAccountUseCase(user_account_repository=user_account_repository)
        hasil = cek_user_use_case.execute(session["user_id"])
        if not hasil.is_success:
            return redirect(url_for("auth.login"))
        return redirect(url_for("auth.dashboard"))

    context = {}

    if request.method == "POST":
        # Mengambil data langsung dari form
        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]
        nama_lengkap = request.form["nama_lengkap"]
        nomor_induk = request.form["nomor_induk"]
        alamat = request.form["alamat"]
        nomor_hp = request.form["nomor_hp"]

        password_service = PasswordService()
        id_ua = UuidGeneratorService()
        id_b = UuidGeneratorService()
        ua_repo = UserAccountRepositorySQLite(users_db)
        b_repo = BiodataRepositorySQLite(users_db)

        use_case_ua = TambahUserAccountUseCase(ua_repo, id_ua, password_service)
        hasil = use_case_ua.execute(
            username=username,
            password=password,
            role=role,
            status="inactive",
        )

        if hasil.is_success:
            user_id = hasil.data

            use_case_b = TambahBiodataUseCase(b_repo, id_b)
            hasil_b = use_case_b.execute(
                nama_lengkap=nama_lengkap,
                nomor_induk=nomor_induk,
                alamat=alamat,
                nomor_hp=nomor_hp,
                id_user=user_id,
            )

            if hasil_b.is_success:
                flash("User dan Biodata berhasil didaftarkan", "success")
                return redirect(url_for("auth.login"))
            else:
                flash("Gagal menambahkan biodata", "error")
                return redirect(url_for("auth.register"))
        else:
            flash("User gagal didaftarkan", "error")
            return redirect(url_for("auth.register"))

    return render_template("pages/auth/register.html", **context)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session:
        user_account_repository = UserAccountRepositorySQLite(users_db)
        cek_user_use_case = CheckUserAccountUseCase(user_account_repository=user_account_repository)
        hasil = cek_user_use_case.execute(session["user_id"])
        if hasil.is_success:
            return redirect(url_for("auth.dashboard"))
        return redirect(url_for("auth.login"))

    context = {}

    if request.method == "POST":
        # Mengambil data dari form
        username = request.form["username"]
        password = request.form["password"]

        # Validasi input (pastikan form tidak kosong)
        if not username or not password:
            flash("Username dan Password harus diisi", "error")
            return redirect(url_for("auth.login"))

        # Mengambil data dari repository untuk validasi
        user_repository = UserAccountRepositorySQLite(users_db)
        password_service = PasswordService()

        # Menggunakan use case untuk login
        login_use_case = LoginUserAccountUseCase(user_repository, password_service)
        hasil = login_use_case.execute(username=username, password=password)

        if hasil.is_success:
            # Ambil User Data
            user_data = hasil.data
            user_id = user_data["user_id"]
            role = user_data["role"]
            status = user_data["status"]

            # Ambil detail data user jika login berhasil
            # ua_repo = UserAccountRepositorySQLite(users_db)
            # b_repo = BiodataRepositorySQLite(users_db)

            # # Menarik detail user berdasarkan ID yang sudah terverifikasi
            # detail_uc = DetailDataUseCase(ua_repo, b_repo)
            # hasil_detail = detail_uc.execute(user_id)

            # Simpan user_id di session untuk akses lebih lanjut
            session["user_id"] = user_id
            session["role"] = role
            session["status"] = status
            flash("Login berhasil", "success")
            return redirect(url_for("auth.dashboard"))
        else:
            flash("Username atau Password salah", "error")
            return redirect(url_for("auth.login"))

    return render_template("pages/auth/login.html", **context)


@auth_bp.route("/logout")
def logout():
    # Menghapus data session
    session.pop("user_id", None)  # Menghapus user_id dari session
    
    # Flash message logout berhasil
    flash("Logout berhasil", "success")

    # Redirect ke halaman login setelah logout
    return redirect(url_for("auth.login"))
    
@auth_bp.route("/dashboard")
def dashboard():
    context = {}
    if "user_id" in session:
        user_account_repository = UserAccountRepositorySQLite(users_db)
        cek_user_use_case = CheckUserAccountUseCase(user_account_repository=user_account_repository)
        hasil = cek_user_use_case.execute(session["user_id"])
        if hasil.is_success:
            # Ambil User ID dari session
            user_id = session["user_id"]

            # Ambil detail data user jika login berhasil
            ua_repo = UserAccountRepositorySQLite(users_db)
            b_repo = BiodataRepositorySQLite(users_db)

            # Menarik detail user berdasarkan ID yang sudah terverifikasi
            detail_uc = DetailDataUseCase(ua_repo, b_repo)
            hasil_detail = detail_uc.execute(user_id)

            context["data"] = hasil_detail.data
            return render_template("pages/auth/dashboard.html", **context)
        return redirect(url_for("auth.dashboard"))
    else:
        return redirect(url_for("auth.login"))

@auth_bp.route("/profile")
def profile():
    context = {}
    if "user_id" in session:
        user_account_repository = UserAccountRepositorySQLite(users_db)
        cek_user_use_case = CheckUserAccountUseCase(user_account_repository=user_account_repository)
        hasil = cek_user_use_case.execute(session["user_id"])
        if hasil.is_success:
            # Ambil User ID dari session
            user_id = session["user_id"]

            # Ambil detail data user jika login berhasil
            ua_repo = UserAccountRepositorySQLite(users_db)
            b_repo = BiodataRepositorySQLite(users_db)

            # Menarik detail user berdasarkan ID yang sudah terverifikasi
            detail_uc = DetailDataUseCase(ua_repo, b_repo)
            hasil_detail = detail_uc.execute(user_id)

            context["data"] = hasil_detail.data
            return render_template("pages/auth/profile.html", **context)
        return redirect(url_for("auth.dashboard"))
    else:
        return redirect(url_for("auth.login"))
    
@auth_bp.route("/profile/<id>/edit_biodata", methods=["GET", "POST"])
def edit_biodata(id):
    context = {}
    password_service = PasswordService()
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    # Mengambil detail dosen berdasarkan ID
    detail_uc = DetailDataUseCase(ua_repo, b_repo)
    hasil_detail = detail_uc.execute(id)

    id_bio_uc = DetailBiodataByUserIdUseCase(b_repo)
    id_bio = id_bio_uc.execute(id)

    # Jika data dosen tidak ditemukan
    if not hasil_detail.is_success or not id_bio.is_success:
        flash("Data biodata tidak ditemukan", "error")
        return redirect(url_for("auth.profile"))

    context["biodata"] = hasil_detail.data

    if request.method == "POST":
        # Data yang akan diupdate
        data_ua = {
            "username": request.form["username"],
            "password": request.form["password"],
            "role": request.form["role"],
            "status": request.form["status"],
        }

        data_b = {
            "nama_lengkap": request.form["nama_lengkap"],
            "nomor_induk": request.form["nomor_induk"],
            "alamat": request.form["alamat"],
            "nomor_hp": request.form["nomor_hp"],
        }

        # Update biodata
        update_b_uc = UpdateBiodataUseCase(b_repo)
        hasil_b = update_b_uc.execute(
            id=id_bio.data.id,
            nama_lengkap=data_b["nama_lengkap"],
            nomor_induk=data_b["nomor_induk"],
            alamat=data_b["alamat"],
            nomor_hp=data_b["nomor_hp"],
            id_user=id
        )

        if hasil_b.is_success:
            flash("dosen berhasil diperbarui", "success")
            return redirect(url_for("auth.profile"))
        else:
            flash(hasil_b.message or "Gagal memperbarui biodata", "error")


    return render_template("pages/auth/edit_biodata.html", **context)
    # return render_template("edit_biodata.html")

@auth_bp.route("/profile/<id>/change_username", methods=["GET", "POST"])
def change_username(id):
    # Logika untuk mengubah username
    context = {}
    password_service = PasswordService()
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    # Mengambil detail dosen berdasarkan ID
    detail_uc = DetailDataUseCase(ua_repo, b_repo)
    hasil_detail = detail_uc.execute(id)

    id_bio_uc = DetailBiodataByUserIdUseCase(b_repo)
    id_bio = id_bio_uc.execute(id)

    # Jika data dosen tidak ditemukan
    if not hasil_detail.is_success or not id_bio.is_success:
        flash("Data username tidak ditemukan", "error")
        return redirect(url_for("auth.profile"))

    context["biodata"] = hasil_detail.data

    if request.method == "POST":
        # Data yang akan diupdate
        data_ua = {
            "username": request.form["username"],
            "password": request.form["password"],
            "role": request.form["role"],
            "status": request.form["status"],
        }

        data_b = {
            "nama_lengkap": request.form["nama_lengkap"],
            "nomor_induk": request.form["nomor_induk"],
            "alamat": request.form["alamat"],
            "nomor_hp": request.form["nomor_hp"],
        }

        # Update user account
        update_ua_uc = UpdateUsernameUserAccountUseCase(ua_repo)
        hasil_ua = update_ua_uc.execute(
            id=id,
            username=data_ua["username"]
        )

        if hasil_ua.is_success:  
            flash("Username berhasil diperbarui", "success")
            return redirect(url_for("auth.profile"))
        else:
            flash(hasil_ua.message or "Gagal memperbarui username", "error")

    return render_template("pages/auth/change_username.html", **context)
    # return render_template("change_username.html")

@auth_bp.route("/daftar-registrasi", methods=["GET"])
def daftar_registrasi():
    context = {
        "daftar_registrasi": []
    }

    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)
    use_case = DaftarRegistrasiUserAccountUseCase(ua_repo, b_repo)

    hasil = use_case.execute()

    if hasil.is_success:
        context["daftar_registrasi"] = hasil.data

    # HTMX
    if request.headers.get("HX-Request") == "true":
        return render_template("pages/auth/list.html", **context)

    return render_template("pages/auth/index.html", **context)

@auth_bp.route("/<id>/update-status", methods=["POST"])
def update_status(id):
    # Inisialisasi repository yang diperlukan
    ua_repo = UserAccountRepositorySQLite(users_db)

    # Menggunakan use case untuk menghapus UserAccount dan Biodata
    update_status_uc = UpdateStatusUserAccountUseCase(ua_repo)

    # Menghapus UserAccount berdasarkan ID
    hasil_ua = update_status_uc.execute(
        id=id,
        status="active"
        )
    if hasil_ua.is_success:
        flash("Status berhasil diperbarui", "success")
        return redirect(url_for("auth.daftar_registrasi"))
    else:
        flash(hasil_ua.message or "Gagal memperbarui status", "error")

@auth_bp.route("/profile/<id>/change_password", methods=["GET", "POST"])
def change_password(id):
    context = {}
    password_service = PasswordService()
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    # Ambil detail user + biodata untuk ditampilkan
    detail_uc = DetailDataUseCase(ua_repo, b_repo)
    hasil_detail = detail_uc.execute(id)

    id_bio_uc = DetailBiodataByUserIdUseCase(b_repo)
    id_bio_res = id_bio_uc.execute(id)

    if not hasil_detail.is_success or not id_bio_res.is_success:
        flash("Data user tidak ditemukan", "error")
        return redirect(url_for("auth.profile"))

    context["biodata"] = hasil_detail.data

    if request.method == "POST":
        old_password = request.form.get("old_password", "")
        new_password = request.form.get("new_password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Validasi basic
        if not old_password or not new_password or not confirm_password:
            flash("Semua field password wajib diisi", "error")
            return render_template("pages/auth/change_password.html", **context)

        if new_password != confirm_password:
            flash("Konfirmasi password baru tidak sama", "error")
            return render_template("pages/auth/change_password.html", **context)

        # Ambil data akun untuk cek password lama
        # NOTE: sesuaikan nama usecase/repo method yang kamu punya untuk ambil user account by id
        user_res = ua_repo.get_by_id(id)  # <- jika berbeda, ganti sesuai repo kamu
        if not user_res:
            flash("User tidak ditemukan", "error")
            return redirect(url_for("auth.profile"))

        # Misal user_res punya atribut .password (hash)
        if not password_service.check_password(old_password, user_res.password):
            flash("Password lama salah", "error")
            return render_template("pages/auth/change_password.html", **context)

        # Update password (hashing dilakukan di usecase)
        update_pw_uc = UpdatePasswordUserAccountUseCase(ua_repo, password_service)
        hasil_pw = update_pw_uc.execute(id=id, password=new_password)

        if hasil_pw.is_success:
            flash("Password berhasil diperbarui", "success")
            return redirect(url_for("auth.profile"))

        flash(hasil_pw.message or "Gagal memperbarui password", "error")

    return render_template("pages/auth/change_password.html", **context)

    