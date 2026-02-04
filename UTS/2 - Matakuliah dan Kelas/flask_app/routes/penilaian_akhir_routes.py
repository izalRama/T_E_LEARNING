from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from penilaian_akhir.application.use_case_penilaian_akhir import DaftarMahasiswaDenganNilaiUseCase
from flask_app.routes.matakuliah_routes import matakuliah_bp, perkuliahan_db
from perkuliahan.infrastructure.sqlite_db.matakuliah_repository_sqlite import (
    MataKuliahRepositorySqlite)
from auth.infrastructure.sqlite_db.repositories.repositories import BiodataRepositorySQLite
from flask_app.routes.dosen_routes import users_db
from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from ..decorators import hx_required

from flask_app.models import Kelas
from flask_app.dto.dto import FilterKelasDTO

from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection_perkuliahan
from penilaian_akhir.infrastructure.sqlite_db.db_settings import get_connection_penilaian

perkuliahan_db = get_connection_perkuliahan()
nilai_db = get_connection_penilaian()
users_db = get_connection_users()

from perkuliahan.application.use_case_kelas import (DaftarKelasDosenUseCase, DaftarKelasUseCase,
    DeleteKelasUseCase, DetailKelasUseCase, FilterKelasUseCase, TambahKelasUseCase,
    UpdateKelasUseCase)

from perkuliahan.infrastructure.sqlite_db.kelas_repository_sqlite import (
    KelasRepositorySqlite,
)
from perkuliahan.infrastructure.uuid.id_services import UuidGeneratorService
penilaian_akhir_bp = Blueprint("penilaian_akhir", __name__, url_prefix="/penilaian_akhir")

@penilaian_akhir_bp.route("/", methods=["GET"])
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
        return render_template("pages/penilaian_akhir/list.html", **context)

    return render_template("pages/penilaian_akhir/index.html", **context)

@penilaian_akhir_bp.route("/tambah", methods=["GET", "POST"])
def tambah():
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

    return render_template("pages/kelas/tambah.html")

@penilaian_akhir_bp.route("/<id>/edit", methods=["GET", "POST"])
def edit(id):
    context = {}
    repository = KelasRepositorySqlite(perkuliahan_db)

    # detail kelas
    detail_uc = DetailKelasUseCase(repository)
    hasil_detail = detail_uc.execute(id)

    if not hasil_detail.is_success:
        flash("Data kelas tidak ditemukan", "error")
        return redirect(url_for("kelas.index"))

    context["kelas"] = hasil_detail.data

    if request.method == "POST":
        data = {
            "nama_kelas": request.form.get("nama_kelas"),
            "id_matakuliah": request.form.get("id_matakuliah"),
            "id_dosen": request.form.get("id_dosen"),
        }

        update_uc = UpdateKelasUseCase(repository)
        hasil = update_uc.execute(id=id, **data)

        if hasil.is_success:
            flash("Kelas berhasil diperbarui", "success")
            return redirect(url_for("kelas.index"))
        else:
            flash(hasil.message or "Gagal memperbarui kelas", "error")

    return render_template("pages/kelas/edit.html", **context)

@penilaian_akhir_bp.route("/<id>/hapus", methods=["POST"])
def hapus(id):
    repository = KelasRepositorySqlite(perkuliahan_db)

    use_case = DeleteKelasUseCase(repository)
    hasil = use_case.execute(id)

    if hasil.is_success:
        flash("Kelas berhasil dihapus", "success")
    else:
        flash(hasil.message or "Gagal menghapus kelas", "error")

    return redirect(url_for("kelas.index"))

from perkuliahan.application.use_case_mahasiswa_kelas import (
    DaftarMahasiswaKelasUseCase,
    TambahMahasiswaKelasUseCase,
    HapusMahasiswaKelasUseCase,
)
from perkuliahan.infrastructure.sqlite_db.mahasiswa_kelas_repository_sqlite import (
    MahasiswaKelasRepositorySqlite,
)

from penilaian_akhir.application.use_case_bobot_penilaian import (
    TambahBobotPenilaianUseCase,
    UpdateBobotPenilaianUseCase,
    BobotByKelasUseCase,
)

from penilaian_akhir.infrastructure.sqlite_db.bobot_penilaian_repository_sqlite import (
    BobotPenilaianSqlite,
)

from penilaian_akhir.application.use_case_penilaian_akhir import (
    TambahNilaiAkhirUseCase,
    UpdateNilaiAkhirUseCase,
    DaftarMahasiswaDenganNilaiUseCase,
)

from penilaian_akhir.infrastructure.sqlite_db.nilai_akhir_repository_sqlite import (
    NilaiAkhirRepositorySqlite,
)

@penilaian_akhir_bp.route("/<id>/detail", methods=["GET"])
def detail(id):
    context = {"id_kelas": id}

    # 🔹 Ambil Data Kelas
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

    # 🔹 Ambil Bobot Penilaian
    bobot_repo = BobotPenilaianSqlite(nilai_db)
    bobot_usecase = BobotByKelasUseCase(bobot_repo)
    hasil_bobot = bobot_usecase.execute(id)

    context["bobot"] = hasil_bobot.data if hasil_bobot.is_success else None

    # 🔹 Ambil Mahasiswa + Nilai (2 DB join di Use Case)
    mk_repo = MahasiswaKelasRepositorySqlite(perkuliahan_db)
    mhs_repo = BiodataRepositorySQLite(users_db)
    nilai_repo = NilaiAkhirRepositorySqlite(nilai_db)
    use_case = DaftarMahasiswaDenganNilaiUseCase(mk_repo, nilai_repo, mhs_repo)

    hasil = use_case.execute(
        id_kelas=id,
        id_matakuliah=kelas.id_matakuliah   # ← FIX DI SINI
    )

    context["daftar_mahasiswa"] = hasil.data if hasil.is_success else []

    return render_template("pages/penilaian_akhir/detail.html", **context)

@penilaian_akhir_bp.route("/<id_kelas>/tambah-update-bobot", methods=["POST"])
def tambah_or_update_bobot(id_kelas):
    repo = BobotPenilaianSqlite(nilai_db)
    id_service = UuidGeneratorService()

    bobot_kehadiran = float(request.form["bobot_kehadiran"])
    bobot_tugas = float(request.form["bobot_tugas"])
    bobot_uts = float(request.form["bobot_uts"])
    bobot_uas = float(request.form["bobot_uas"])

    # 🔎 cek apakah bobot sudah ada
    bobot_usecase = BobotByKelasUseCase(repo)
    hasil_bobot = bobot_usecase.execute(id_kelas)

    if hasil_bobot.is_success and hasil_bobot.data:
        # ================= UPDATE =================
        update_uc = UpdateBobotPenilaianUseCase(repo)
        hasil = update_uc.execute(
            id=hasil_bobot.data.id,
            bobot_kehadiran=bobot_kehadiran,
            bobot_tugas=bobot_tugas,
            bobot_uts=bobot_uts,
            bobot_uas=bobot_uas,
            id_kelas=id_kelas
        )

        flash("Bobot berhasil diperbarui" if hasil.is_success else hasil.message, "info")

    else:
        # ================= TAMBAH =================
        tambah_uc = TambahBobotPenilaianUseCase(repo, id_service)
        hasil = tambah_uc.execute(
            bobot_kehadiran=bobot_kehadiran,
            bobot_tugas=bobot_tugas,
            bobot_uts=bobot_uts,
            bobot_uas=bobot_uas,
            id_kelas=id_kelas
        )

        flash("Bobot berhasil ditambahkan" if hasil.is_success else hasil.message, "success")

    return redirect(url_for("penilaian_akhir.detail", id=id_kelas))

@penilaian_akhir_bp.route("/nilai/tambah/<id_kelas>", methods=["POST"])
def tambah_nilai(id_kelas):
    # 🔎 cek apakah bobot sudah ada
    bobot_repo = BobotPenilaianSqlite(nilai_db)
    bobot_usecase = BobotByKelasUseCase(bobot_repo)
    hasil_bobot = bobot_usecase.execute(id_kelas)

    if hasil_bobot.is_success and hasil_bobot.data:
        # Ambil data dari form
        kehadiran = float(request.form["kehadiran"])
        rata_tugas = float(request.form["rata_tugas"])
        uts = float(request.form["uts"])
        uas = float(request.form["uas"])
        id_mahasiswa = request.form["id_mahasiswa"]
        id_matakuliah = request.form["id_matakuliah"]

        bobot_kehadiran=hasil_bobot.data.bobot_kehadiran
        bobot_tugas=hasil_bobot.data.bobot_tugas
        bobot_uts=hasil_bobot.data.bobot_uts
        bobot_uas=hasil_bobot.data.bobot_uas

        # Hitung nilai akhir otomatis (contoh pakai bobot default)
        nilai_akhir = (kehadiran*(bobot_kehadiran/100)) + (rata_tugas*(bobot_tugas/100)) + (uts*(bobot_uts/100)) + (uas*(bobot_uas/100))

        # Tentukan grade
        if nilai_akhir >= 85:
            grade = "A"
        elif nilai_akhir >= 70:
            grade = "B"
        elif nilai_akhir >= 60:
            grade = "C"
        elif nilai_akhir >= 50:
            grade = "D"
        else:
            grade = "E"

        # Repository & Use Case
        repo = NilaiAkhirRepositorySqlite(nilai_db)

        # 🔥 CEK NILAI SUDAH ADA ATAU BELUM
        nilai_lama = repo.get_by_mahasiswa_matakuliah(id_mahasiswa, id_matakuliah)

        if nilai_lama:
            # ================= UPDATE =================
            use_case = UpdateNilaiAkhirUseCase(repo)
            hasil = use_case.execute(
                id=nilai_lama.id,
                kehadiran=kehadiran,
                rata_tugas=rata_tugas,
                uts=uts,
                uas=uas,
                nilai_akhir=nilai_akhir,
                grade=grade,
                id_matakuliah=id_matakuliah,
                id_mahasiswa=id_mahasiswa
            )
            flash("Nilai diperbarui & dihitung ulang", "success")

        else:
            # ================= INSERT =================
            id_gen = UuidGeneratorService()
            use_case = TambahNilaiAkhirUseCase(repo, id_gen)
            hasil = use_case.execute(
                kehadiran,
                rata_tugas,
                uts,
                uas,
                nilai_akhir,
                grade,
                id_matakuliah,
                id_mahasiswa
            )
            flash("Nilai berhasil ditambahkan", "success")

        return redirect(url_for("penilaian_akhir.detail", id=id_kelas))
    else:
        flash("Masukkan nilai bobot penilaian terlebih dahulu", "error")
        return redirect(url_for("penilaian_akhir.detail", id=id_kelas))


# @penilaian_akhir_bp.route("/nilai/tambah/<id_kelas>/<id_matakuliah>/<id_mahasiswa>", methods=["POST"])
# def tambah_nilai(id_kelas, id_matakuliah, id_mahasiswa):
#     if request.method == "POST":
#         # Ambil data dari form
#         kehadiran = float(request.form["kehadiran"])
#         rata_tugas = float(request.form["rata_tugas"])
#         uts = float(request.form["uts"])
#         uas = float(request.form["uas"])
#         id_mahasiswa = id_mahasiswa
#         id_matakuliah = id_matakuliah

#         # Hitung nilai akhir otomatis (contoh pakai bobot default)
#         nilai_akhir = (kehadiran*0.1) + (rata_tugas*0.2) + (uts*0.3) + (uas*0.4)

#         # Tentukan grade
#         if nilai_akhir >= 85:
#             grade = "A"
#         elif nilai_akhir >= 70:
#             grade = "B"
#         elif nilai_akhir >= 60:
#             grade = "C"
#         elif nilai_akhir >= 50:
#             grade = "D"
#         else:
#             grade = "E"

#         # Repository & Use Case
#         repo = NilaiAkhirRepositorySqlite(nilai_db)
#         id_gen = UuidGeneratorService()
#         use_case = TambahNilaiAkhirUseCase(repo, id_gen)

#         hasil = use_case.execute(
#             kehadiran,
#             rata_tugas,
#             uts,
#             uas,
#             nilai_akhir,
#             grade,
#             id_matakuliah,
#             id_mahasiswa
#         )

#         if hasil.is_success:
#             flash("Nilai berhasil ditambahkan", "success")
#             return redirect(url_for("penilaian_akhir.detail", id=id_kelas))
#         else:
#             flash("Gagal menambahkan nilai", "error")

#         return redirect(request.referrer)
    
#     return render_template("pages/penilaian_akhir/tambah.html")


@penilaian_akhir_bp.route("/mahasiswa-kelas/<id>/hapus", methods=["POST"])
def hapus_mahasiswa_kelas(id):
    repo = MahasiswaKelasRepositorySqlite(perkuliahan_db)

    use_case = HapusMahasiswaKelasUseCase(repo)
    hasil = use_case.execute(id)

    if hasil.is_success:
        flash("Mahasiswa dikeluarkan dari kelas", "success")
    else:
        flash("Gagal menghapus mahasiswa dari kelas", "error")

    return redirect(request.referrer)
