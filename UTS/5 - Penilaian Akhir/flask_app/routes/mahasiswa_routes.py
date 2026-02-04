from flask import Blueprint, render_template, request, redirect, url_for, flash
from auth.infrastructure.sqlite_db.repositories.repositories import (BiodataRepositorySQLite,
    UserAccountRepositorySQLite)
from auth.application.use_case_baru import (DaftarMahasiswaUserAccountUseCase,
    DeleteBiodataUseCase, DeleteUserAccountUseCase, DetailBiodataByUserIdUseCase,
    DetailDataUseCase, TambahBiodataUseCase, TambahUserAccountUseCase, UpdateBiodataUseCase,
    UpdateUserAccountUseCase)
from auth.domain.entities.entities import Biodata, UserAccount
from auth.infrastructure.services.services import PasswordService
from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from ..decorators import hx_required

from flask_app.models import Mahasiswa
from flask_app.dto.dto import FilterMahasiswaDTO

from perkuliahan.application.use_case_mahasiswa import (
    DaftarMahasiswaUseCase,
    FilterMahasiswaUseCase,
    TambahMahasiswaUseCase,
    DetailMahasiswaUseCase,
    UpdateMahasiswaUseCase,
    DeleteMahasiswaUseCase,
)

from perkuliahan.infrastructure.sqlite_db.mahasiswa_repository_sqlite import (
    MahasiswaRepositorySqlite,
)
from perkuliahan.infrastructure.uuid.id_services import UuidGeneratorService

users_db = get_connection_users()

mahasiswa_bp = Blueprint("mahasiswa", __name__, url_prefix="/mahasiswa")

@mahasiswa_bp.route("/", methods=["GET"])
def index():
    context = {
        "daftar_mahasiswa": [],
        "params": {},
    }

    params = request.args.to_dict()

    # jika ada q → cari nama_mahasiswa / nim
    if "q" in params and params["q"]:
        params["nama_mahasiswa"] = params["q"]

    dto = FilterMahasiswaDTO(**params)
    context["params"] = dto.model_dump()

    # repository = MahasiswaRepositorySqlite()
    # filter_data = dto.model_dump(exclude_none=True)

    # if not filter_data:
    #     use_case = DaftarMahasiswaUseCase(repository)
    #     hasil = use_case.execute()
    # else:
    #     use_case = FilterMahasiswaUseCase(repository)
    #     hasil = use_case.execute(filter=filter_data)

    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)
    use_case = DaftarMahasiswaUserAccountUseCase(ua_repo, b_repo)

    hasil = use_case.execute()

    if hasil.is_success:
        context["daftar_mahasiswa"] = hasil.data

    # HTMX
    if request.headers.get("HX-Request") == "true":
        return render_template("pages/mahasiswa/list.html", **context)

    return render_template("pages/mahasiswa/index.html", **context)

@mahasiswa_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    repository = MahasiswaRepositorySqlite()
    id_service = UuidGeneratorService()
    password_service = PasswordService()
    id_ua = UuidGeneratorService()
    id_b = UuidGeneratorService()
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    if request.method == "POST":

        use_case_ua = TambahUserAccountUseCase(ua_repo, id_ua, password_service)
        hasil = use_case_ua.execute(
            username=request.form["username"],
            password=request.form["password"],
            role=request.form["role"],
            status="active",
        )

        if hasil.is_success:
            user_id = hasil.data

            use_case_b = TambahBiodataUseCase(b_repo, id_b)
            hasil_b = use_case_b.execute(
                nama_lengkap=request.form["nama_lengkap"],
                nomor_induk=request.form["nomor_induk"],
                alamat=request.form["alamat"],
                nomor_hp=request.form["nomor_hp"],
                id_user=user_id,
            )

            if hasil_b.is_success:
                flash("Mahasiswa berhasil ditambahkan", "success")
                return redirect(url_for("mahasiswa.index"))

        flash("Gagal menambahkan mahasiswa", "error")


    return render_template("pages/mahasiswa/tambah.html")

@mahasiswa_bp.route("/<id>/edit", methods=["GET", "POST"])
def edit(id):
    context = {}
    repository = MahasiswaRepositorySqlite()
    password_service = PasswordService()
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    # Mengambil detail mahasiswa berdasarkan ID
    detail_uc = DetailDataUseCase(ua_repo, b_repo)
    hasil_detail = detail_uc.execute(id)

    id_bio_uc = DetailBiodataByUserIdUseCase(b_repo)
    id_bio = id_bio_uc.execute(id)

    # Jika data mahasiswa tidak ditemukan
    if not hasil_detail.is_success or not id_bio.is_success:
        flash("Data mahasiswa tidak ditemukan", "error")
        return redirect(url_for("mahasiswa.index"))

    context["mahasiswa"] = hasil_detail.data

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
        update_ua_uc = UpdateUserAccountUseCase(ua_repo, password_service)
        hasil_ua = update_ua_uc.execute(
            id=id,
            username=data_ua["username"],
            password=data_ua["password"],
            role=data_ua["role"],
            status=data_ua["status"]
        )

        if hasil_ua.is_success:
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
                flash("Mahasiswa berhasil diperbarui", "success")
                return redirect(url_for("mahasiswa.index"))
            else:
                flash(hasil_b.message or "Gagal memperbarui biodata mahasiswa", "error")
        else:
            flash(hasil_ua.message or "Gagal memperbarui akun mahasiswa", "error")

    return render_template("pages/mahasiswa/edit.html", **context)


@mahasiswa_bp.route("/<id>/hapus", methods=["POST"])
def hapus(id):
    # Inisialisasi repository yang diperlukan
    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)

    # Menggunakan use case untuk menghapus UserAccount dan Biodata
    delete_ua_uc = DeleteUserAccountUseCase(ua_repo)
    delete_b_uc = DeleteBiodataUseCase(b_repo)

    # Menghapus UserAccount berdasarkan ID
    hasil_ua = delete_ua_uc.execute(id)
    if hasil_ua.is_success:
        # Jika berhasil menghapus UserAccount, lanjutkan menghapus Biodata
        hasil_b = delete_b_uc.execute(id)
        if hasil_b.is_success:
            flash("Mahasiswa berhasil dihapus", "success")
        else:
            flash(hasil_b.message or "Gagal menghapus biodata mahasiswa", "error")
    else:
        flash(hasil_ua.message or "Gagal menghapus akun mahasiswa", "error")

    # Redirect kembali ke halaman utama setelah penghapusan
    return redirect(url_for("mahasiswa.index"))

