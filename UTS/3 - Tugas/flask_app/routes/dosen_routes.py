from flask import Blueprint, render_template, request, redirect, url_for, flash
from perkuliahan.domain.repositories.repositories import DosenRepository
from perkuliahan.infrastructure.sqlite_db.dosen_repository_sqlite import DosenRepositorySqlite
from auth.infrastructure.sqlite_db.repositories.repositories import (BiodataRepositorySQLite,
    UserAccountRepositorySQLite)
from auth.application.use_case_baru import (DaftarDosenUserAccountUseCase, DeleteBiodataUseCase,
    DeleteUserAccountUseCase, DetailBiodataByUserIdUseCase, DetailDataUseCase,
    TambahBiodataUseCase, TambahUserAccountUseCase, UpdateBiodataUseCase, UpdateUserAccountUseCase)
from auth.infrastructure.services.services import PasswordService

from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from ..decorators import hx_required
from flask_app.models import Dosen
from perkuliahan.application.use_case_dosen import (CariDosenUseCase, DaftarDosenUseCase,
    DeleteDosenUseCase, DetailDosenUseCase, FilterDosenUseCase, TambahDosenUseCase,
    UpdateDosenUseCase)
from perkuliahan.infrastructure.uuid.id_services import UuidGeneratorService
from perkuliahan.infrastructure.sqlite_db.dosen_repository_sqlite import (
    DosenRepositorySqlite,
)
from ..utils import validasi
from flask_app.dto.dto import FilterDosenDTO

users_db = get_connection_users()

dosen_bp = Blueprint("dosen", __name__, url_prefix="/dosen")

@dosen_bp.route("/", methods=["GET"])
def index():
    context = {
        "daftar_dosen": []
    }

    ua_repo = UserAccountRepositorySQLite(users_db)
    b_repo = BiodataRepositorySQLite(users_db)
    use_case = DaftarDosenUserAccountUseCase(ua_repo, b_repo)

    hasil = use_case.execute()

    if hasil.is_success:
        context["daftar_dosen"] = hasil.data

    # HTMX
    if request.headers.get("HX-Request") == "true":
        return render_template("pages/dosen/list.html", **context)

    return render_template("pages/dosen/index.html", **context)


@dosen_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    repository = DosenRepositorySqlite()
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
                flash("Dosen berhasil ditambahkan", "success")
                return redirect(url_for("dosen.index"))

        flash("Gagal menambahkan dosen", "error")


    return render_template("pages/dosen/tambah.html")

@dosen_bp.route("/<id>/edit", methods=["GET", "POST"])
def edit(id):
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
        flash("Data dosen tidak ditemukan", "error")
        return redirect(url_for("dosen.index"))

    context["dosen"] = hasil_detail.data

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
                flash("dosen berhasil diperbarui", "success")
                return redirect(url_for("dosen.index"))
            else:
                flash(hasil_b.message or "Gagal memperbarui biodata dosen", "error")
        else:
            flash(hasil_ua.message or "Gagal memperbarui akun dosen", "error")

    return render_template("pages/dosen/edit.html", **context)

@dosen_bp.route("/<id>/hapus", methods=["POST"])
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
            flash("Dosen berhasil dihapus", "success")
        else:
            flash(hasil_b.message or "Gagal menghapus biodata dosen", "error")
    else:
        flash(hasil_ua.message or "Gagal menghapus akun dosen", "error")

    # Redirect kembali ke halaman utama setelah penghapusan
    return redirect(url_for("dosen.index"))

