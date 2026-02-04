from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection_perkuliahan
from perkuliahan.application.use_case_mahasiswa import DeleteMahasiswaUseCase
from flask_app.routes.dosen_routes import users_db
from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from perkuliahan.infrastructure.sqlite_db.matakuliah_repository_sqlite import (
    MataKuliahRepositorySqlite)
from auth.infrastructure.sqlite_db.repositories.repositories import (BiodataRepositorySQLite,
    UserAccountRepositorySQLite)
from perkuliahan.application.use_case_matakuliah import DaftarMataKuliahUseCase
from auth.application.use_case_baru import (DaftarDosenUserAccountUseCase,
    DaftarMahasiswaUserAccountUseCase)
from ..decorators import hx_required

from flask_app.models import Kelas
from flask_app.dto.dto import FilterKelasDTO

from perkuliahan.application.use_case_kelas import (DaftarKelasDosenUseCase, DaftarKelasUseCase,
    DeleteKelasUseCase, DetailKelasUseCase, FilterKelasUseCase, TambahKelasUseCase,
    UpdateKelasUseCase)

from perkuliahan.infrastructure.sqlite_db.kelas_repository_sqlite import (
    KelasRepositorySqlite,
)
from perkuliahan.infrastructure.uuid.id_services import UuidGeneratorService

mk_db = get_connection_perkuliahan()
perkuliahan_db = get_connection_perkuliahan()
users_db = get_connection_users()

kelas_bp = Blueprint("kelas", __name__, url_prefix="/kelas")

@kelas_bp.route("/", methods=["GET"])
def index():
    if "user_id" not in session:
        flash("Silakan login", "error")
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    role = session["role"]

    kelas_repo = KelasRepositorySqlite(perkuliahan_db)
    matakuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    dosen_repo = BiodataRepositorySQLite(users_db)
    mahasiswa_kelas_repo = MahasiswaKelasRepositorySqlite(perkuliahan_db)

    use_case = DaftarKelasDosenUseCase(
        kelas_repo,
        matakuliah_repo,
        dosen_repo,
        mahasiswa_kelas_repo
    )

    hasil = use_case.execute(user_id=user_id, role=role)

    context = {"daftar_kelas": hasil.data if hasil.is_success else []}
    # HTMX
    if request.headers.get("HX-Request") == "true":
        return render_template("pages/kelas/list.html", **context)

    return render_template("pages/kelas/index.html", **context)

@kelas_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
    context = {}
    matakuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    dosen_repo = UserAccountRepositorySQLite(users_db)
    bio_dosen_repo = BiodataRepositorySQLite(users_db)

    uc_matakuliah = DaftarMataKuliahUseCase(matakuliah_repo)
    uc_dosen = DaftarDosenUserAccountUseCase(dosen_repo, bio_dosen_repo)

    daftar_matakuliah = uc_matakuliah.execute()
    daftar_dosen = uc_dosen.execute()

    if daftar_matakuliah.is_success and daftar_dosen.is_success:
        context["daftar_matakuliah"] = daftar_matakuliah.data
        context["daftar_dosen"] = daftar_dosen.data
    else:
        context["daftar_matakuliah"] = []
        context["daftar_dosen"] = []

    repository = KelasRepositorySqlite(perkuliahan_db)
    id_service = UuidGeneratorService()

    if request.method == "POST":
        kelas = Kelas(
            nama_kelas=request.form["nama_kelas"],
            id_matakuliah=request.form["id_matakuliah"],
            id_dosen=request.form["id_dosen"],
        )

        use_case = TambahKelasUseCase(repository, id_service)
        hasil = use_case.execute(**kelas.model_dump(exclude={"id"}))

        if hasil.is_success:
            flash("Kelas berhasil ditambahkan", "success")
            return redirect(url_for("kelas.index"))
        else:
            flash("Gagal menambahkan kelas", "error")

    return render_template("pages/kelas/tambah.html", **context)

@kelas_bp.route("/<id>/edit", methods=["GET", "POST"])
def edit(id):
    context = {}

    # ===== dropdown data (sama persis seperti tambah) =====
    matakuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    dosen_repo = UserAccountRepositorySQLite(users_db)
    bio_dosen_repo = BiodataRepositorySQLite(users_db)

    uc_matakuliah = DaftarMataKuliahUseCase(matakuliah_repo)
    uc_dosen = DaftarDosenUserAccountUseCase(dosen_repo, bio_dosen_repo)

    daftar_matakuliah = uc_matakuliah.execute()
    daftar_dosen = uc_dosen.execute()

    if daftar_matakuliah.is_success and daftar_dosen.is_success:
        context["daftar_matakuliah"] = daftar_matakuliah.data
        context["daftar_dosen"] = daftar_dosen.data
    else:
        context["daftar_matakuliah"] = []
        context["daftar_dosen"] = []

    # ===== ambil detail kelas =====
    kelas_repo = KelasRepositorySqlite(perkuliahan_db)

    # DetailKelasUseCase kamu butuh 3 repo (sesuai kode awalmu)
    detail_uc = DetailKelasUseCase(kelas_repo, matakuliah_repo, bio_dosen_repo)
    hasil_detail = detail_uc.execute(id)

    if hasil_detail.is_success:
        context["kelas"] = hasil_detail.data   # ✅ penting: pakai .data
    else:
        flash(hasil_detail.message or "Data kelas tidak ditemukan", "error")
        return redirect(url_for("kelas.index"))

    # ===== update =====
    if request.method == "POST":
        data = {
            "nama_kelas": request.form.get("nama_kelas"),
            "id_matakuliah": request.form.get("id_matakuliah"),
            "id_dosen": request.form.get("id_dosen"),
        }

        update_uc = UpdateKelasUseCase(kelas_repo)
        hasil_update = update_uc.execute(id=id, **data)

        if hasil_update.is_success:
            flash("Kelas berhasil diperbarui", "success")
            return redirect(url_for("kelas.index"))
        else:
            flash(hasil_update.message or "Gagal memperbarui kelas", "error")

            # biar form tetap menampilkan input terbaru setelah gagal
            context["kelas"].nama_kelas = data["nama_kelas"]
            context["kelas"].id_matakuliah = data["id_matakuliah"]
            context["kelas"].id_dosen = data["id_dosen"]

    return render_template("pages/kelas/edit.html", **context)

@kelas_bp.route("/<id>/hapus", methods=["POST"])
def hapus(id):
    # repository = KelasRepositorySqlite(perkuliahan_db)
    kelas_repo = KelasRepositorySqlite(perkuliahan_db)

    mk_repo = MahasiswaKelasRepositorySqlite(mk_db)

    # use_case = DeleteKelasUseCase(repository)
    # hasil = use_case.execute(id)

    kelas_uc = DeleteKelasUseCase(kelas_repo)
    mk_uc = HapusMahasiswaKelasByIdKelasUseCase(mk_repo)

    hapus_mk = mk_uc.execute(id)

    if hapus_mk.is_success:
        hapus_kelas = kelas_uc.execute(id)
        if hapus_kelas.is_success:
            flash("Kelas berhasil dihapus", "success")
    else:
        flash(hapus_kelas.message or "Gagal menghapus kelas", "error")

    return redirect(url_for("kelas.index"))

from perkuliahan.application.use_case_mahasiswa_kelas import (DaftarMahasiswaKelasUseCase,
    HapusMahasiswaKelasByIdKelasUseCase, HapusMahasiswaKelasByIdMahasiswaUseCase,
    HapusMahasiswaKelasUseCase, TambahMahasiswaKelasUseCase)
from perkuliahan.infrastructure.sqlite_db.mahasiswa_kelas_repository_sqlite import (
    MahasiswaKelasRepositorySqlite,
)

@kelas_bp.route("/<id>/detail", methods=["GET"])
def detail(id):
    context = {"id_kelas": id}

    kelas_repo = KelasRepositorySqlite(perkuliahan_db)
    kelas = kelas_repo.get_by_id(id)

    if not kelas:
        flash("Kelas tidak ditemukan", "error")
        return redirect(url_for("penilaian_akhir.index"))
    
    context["kelas"] = kelas

    dosen_repo = BiodataRepositorySQLite(users_db)
    dosen = dosen_repo.get_by_id_user(kelas.id_dosen)
    matakuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    matakuliah = matakuliah_repo.get_by_id(kelas.id_matakuliah)
    
    context["dosen"] = dosen
    context["matakuliah"] = matakuliah

    add_mahasiswa_repo = UserAccountRepositorySQLite(users_db)
    bio_mahasiswa_repo = BiodataRepositorySQLite(users_db)

    uc_mahasiswa = DaftarMahasiswaUserAccountUseCase(add_mahasiswa_repo, bio_mahasiswa_repo)

    daftar_mahasiswa_add = uc_mahasiswa.execute()

    if daftar_mahasiswa_add.is_success:
        context["daftar_mahasiswa_add"] = daftar_mahasiswa_add.data
    else:
        context["daftar_mahasiswa_add"] = []
    
    mahasiswa_kelas_repo = MahasiswaKelasRepositorySqlite(perkuliahan_db)
    mahasiswa_repo = BiodataRepositorySQLite(users_db)
    kelas_repo = KelasRepositorySqlite(perkuliahan_db)
    mata_kuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    dosen_repo = BiodataRepositorySQLite(users_db)

    use_case = DaftarMahasiswaKelasUseCase(mahasiswa_kelas_repo, mahasiswa_repo, kelas_repo, mata_kuliah_repo, dosen_repo)
    hasil = use_case.execute(id_kelas=id)

    if hasil.is_success:
        context["daftar_mahasiswa"] = hasil.data
    else:
        context["daftar_mahasiswa"] = []

    return render_template("pages/kelas/detail.html", **context)

    

@kelas_bp.route("/<id_kelas>/tambah-mahasiswa", methods=["POST"])
def tambah_mahasiswa(id_kelas):
    repo = MahasiswaKelasRepositorySqlite(mk_db)
    id_service = UuidGeneratorService()

    id_mahasiswa = request.form["id_mahasiswa"]

    use_case = TambahMahasiswaKelasUseCase(repo, id_service)
    hasil = use_case.execute(id_mahasiswa=id_mahasiswa, id_kelas=id_kelas)

    if hasil.is_success:
        flash("Mahasiswa berhasil ditambahkan ke kelas", "success")
    else:
        flash("Gagal menambahkan mahasiswa", "error")

    return redirect(url_for("kelas.detail", id=id_kelas))

@kelas_bp.route("/mahasiswa-kelas/<id_mahasiswa>/hapus", methods=["POST"])
def hapus_mahasiswa_kelas(id_mahasiswa):
    repo = MahasiswaKelasRepositorySqlite(mk_db)

    use_case = HapusMahasiswaKelasByIdMahasiswaUseCase(repo)
    hasil = use_case.execute(id_mahasiswa)

    if hasil.is_success:
        flash("Mahasiswa dikeluarkan dari kelas", "success")
        print("Mahasiswa dikeluarkan dari kelas")
    else:
        flash("Gagal menghapus mahasiswa dari kelas", "error")
        print("Gagal menghapus mahasiswa dari kelas")

    return redirect(request.referrer)
