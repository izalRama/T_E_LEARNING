import datetime
import flask, os
import flask
from flask import Blueprint, render_template, request, url_for, redirect, flash, session, current_app, send_from_directory
from flask_app.models import PenilaianTugas, PenyerahanTugas, Tugas
from flask_app.dto.dto import FilterTugasDTO
from datetime import datetime
from werkzeug.utils import secure_filename

from manajemen_tugas.application.use_case_tugass import (DaftarPenyerahanTugasUseCase,
    DaftarTugasUseCase, DeleteTugasUseCase, DetailTugasUseCase, TambahPenilaianTugasUseCase,
    TambahPenyerahanTugasUseCase, TambahTugasUseCase, UpdateTugasUseCase)

from manajemen_tugas.infrastructure.sqlite_db.tugas_repository_sqlite import (
    PenilaianTugasRepositorySqlite, PenyerahanTugasRepositorySqlite, TugasRepositorySqlite)



from manajemen_tugas.infrastructure.uuid.id_services import UuidGeneratorService
from manajemen_tugas.infrastructure.sqlite_db.db_settings import get_connection_tugas
from perkuliahan.infrastructure.sqlite_db.kelas_repository_sqlite import KelasRepositorySqlite
from perkuliahan.infrastructure.sqlite_db.matakuliah_repository_sqlite import (
    MataKuliahRepositorySqlite)
from auth.infrastructure.sqlite_db.repositories.repositories import BiodataRepositorySQLite
from perkuliahan.application.use_case_kelas import DaftarKelasDosenUseCase
from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection_perkuliahan
from auth.infrastructure.sqlite_db.db_settings import get_connection_users
from manajemen_tugas.application.use_case_tugass import (
    DaftarTugasKelasUseCase)
from perkuliahan.infrastructure.sqlite_db.mahasiswa_kelas_repository_sqlite import (
    MahasiswaKelasRepositorySqlite)

tugas_db = get_connection_tugas()
perkuliahan_db = get_connection_perkuliahan()
users_db = get_connection_users()

tugas_bp = Blueprint("tugas", __name__, url_prefix="/tugas")

@tugas_bp.route("/", methods=["GET"])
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

    return render_template("pages/tugas/index.html", **context)

@tugas_bp.route("/<id_kelas>", methods=["GET"])
def daftar_tugas_kelas(id_kelas):
    context = {}

    # 🔹 Ambil Data Kelas
    kelas_repo = KelasRepositorySqlite(perkuliahan_db)
    kelas = kelas_repo.get_by_id(id_kelas)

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

    # ambil user + role dari session/login kamu
    user_id = session["user_id"]
    role = session["role"]  # "dosen" / "mahasiswa"

    tugas_repo = TugasRepositorySqlite(tugas_db)
    penyerahan_repo = PenyerahanTugasRepositorySqlite(tugas_db)
    penilaian_repo = PenilaianTugasRepositorySqlite(tugas_db)

    uc_list = DaftarTugasKelasUseCase(tugas_repo, penyerahan_repo, penilaian_repo)

    # ===== dosen tambah tugas =====
    if request.method == "POST":
        if role != "dosen":
            flash("Akses ditolak", "error")
            return redirect(url_for("tugas.daftar_tugas_kelas", id_kelas=id_kelas))

        # bikin entitas tugas
        tugas = Tugas(
            id=UuidGeneratorService().generate(),
            deskripsi=request.form["deskripsi"],
            nama_tugas=request.form["nama_tugas"],
            batas_waktu=request.form["batas_waktu"],
            nama_matakuliah=request.form["nama_matakuliah"],
            id_kelas=id_kelas,
            status=request.form.get("status", "aktif"),
        )
        tambah_uc = TambahTugasUseCase(tugas_repo)  # kalau kamu punya usecase
        hasil_tambah = tambah_uc.execute(**tugas.model_dump())

        if hasil_tambah.is_success:
            flash("Tugas berhasil ditambahkan", "success")
        else:
            flash(hasil_tambah.message or "Gagal menambahkan tugas", "error")

        return redirect(url_for("tugas.daftar_tugas_kelas", id_kelas=id_kelas))

    # ===== list tugas =====
    hasil = uc_list.execute(id_kelas=id_kelas, user_id=user_id, role=role)
    context["daftar_tugas"] = hasil.data if hasil.is_success else []
    context["role"] = role
    context["id_kelas"] = id_kelas

    return render_template("pages/tugas/daftar_tugas.html", **context)

@tugas_bp.route("/<id_kelas>/tambah", methods=["GET", "POST"])
def tambah(id_kelas):
    context = {}
    context["id_kelas"] = id_kelas
    repository = TugasRepositorySqlite(tugas_db)
    id_service = UuidGeneratorService()

    if request.method == "POST":
        use_case = TambahTugasUseCase(repository, id_service)

        hasil = use_case.execute(
            nama_tugas=request.form["nama_tugas"],
            deskripsi=request.form.get("deskripsi"),
            batas_waktu=request.form["batas_waktu"],
            id_kelas=id_kelas,
        )

        if hasil.is_success:
            flash("Tugas berhasil ditambahkan", "success")
            return redirect(url_for('tugas.daftar_tugas_kelas', id_kelas=id_kelas))

        flash(hasil.message or "Gagal menambahkan tugas", "error")

    return render_template("pages/tugas/tambah.html", **context)


ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "ppt", "pptx", "xls", "xlsx", "zip", "rar", "png", "jpg", "jpeg"}

def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@tugas_bp.route("/<id_tugas>/submit", methods=["GET", "POST"])
def submit(id_tugas):
    # ====== proteksi login sederhana ======
    if "user_id" not in session:
        flash("Silakan login terlebih dahulu", "error")
        return redirect(url_for("auth.login"))

    id_mahasiswa = session["user_id"]

    tugas_repo = TugasRepositorySqlite(tugas_db)
    penyerahan_repo = PenyerahanTugasRepositorySqlite(tugas_db)
    id_service = UuidGeneratorService()

    # ====== ambil detail tugas ======
    tugas = tugas_repo.get_by_id(id_tugas)
    if not tugas:
        flash("Tugas tidak ditemukan", "error")
        return redirect(url_for("tugas.index"))

    # ====== cari penyerahan terakhir mahasiswa untuk tugas ini ======
    penyerahan_terakhir = None
    semua_penyerahan_mhs = penyerahan_repo.get_by_id_mahasiswa(id_mahasiswa) or []

    # filter yang id_tugas sama
    kandidat = [p for p in semua_penyerahan_mhs if getattr(p, "id_tugas", None) == id_tugas]

    # pilih yang paling baru (kalau format waktu ISO, sorting string aman)
    if kandidat:
        kandidat_sorted = sorted(
            kandidat,
            key=lambda x: getattr(x, "waktu_penyerahan", "") or "",
            reverse=True
        )
        penyerahan_terakhir = kandidat_sorted[0]

    if request.method == "POST":
        file = request.files.get("dokumen")

        if not file or not file.filename or file.filename.strip() == "":
            flash("Dokumen wajib diupload", "error")
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash("Format file tidak didukung. Gunakan PDF/DOCX/dll.", "error")
            return redirect(request.url)

        # ====== siapkan folder upload ======
        upload_folder = current_app.config["UPLOAD_FOLDER_TUGAS"]
        os.makedirs(upload_folder, exist_ok=True)

        original_name = secure_filename(file.filename)
        ext = original_name.rsplit(".", 1)[1].lower()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_name = f"{id_kelas_safe(tugas.id_kelas)}_{id_tugas}_{id_mahasiswa}_{timestamp}.{ext}"

        file_path = os.path.join(upload_folder, unique_name)
        file.save(file_path)

        dokumen_value = unique_name
        now_iso = datetime.now().isoformat()

        # ====== update atau add ======
        if penyerahan_terakhir:
            # Pastikan atribut ini memang ada di object PenyerahanTugas kamu
            penyerahan_terakhir.dokumen = dokumen_value
            penyerahan_terakhir.waktu_penyerahan = now_iso

            try:
                penyerahan_repo.update(penyerahan_terakhir)
                flash("Dokumen berhasil diperbarui", "success")
            except Exception as e:
                flash(f"Gagal memperbarui dokumen: {e}", "error")
                return redirect(request.url)

        else:
            uc_penyerahan = TambahPenyerahanTugasUseCase(penyerahan_repo, id_service)
            hasil_add = uc_penyerahan.execute(
                dokumen=dokumen_value,
                waktu_penyerahan=now_iso,
                id_tugas=id_tugas,
                id_mahasiswa=id_mahasiswa,
            )

            if hasattr(hasil_add, "is_success") and not hasil_add.is_success:
                flash(hasil_add.message or "Gagal menyerahkan tugas", "error")
                return redirect(request.url)

            flash("Tugas berhasil diserahkan", "success")

        return redirect(url_for("tugas.daftar_tugas_kelas", id_kelas=tugas.id_kelas))

    return render_template(
        "pages/tugas/submit.html",
        tugas=tugas,
        penyerahan_terakhir=penyerahan_terakhir
    )

def id_kelas_safe(id_kelas: str) -> str:
    """
    Biar nama file aman buat filesystem.
    """
    if not id_kelas:
        return "kelas"
    return "".join([c if c.isalnum() or c in ("-", "_") else "_" for c in str(id_kelas)])

@tugas_bp.route("/<id_tugas>/penyerahan", methods=["GET"])
def daftar_penyerahan(id_tugas):
    # Proteksi role (opsional, sesuaikan)
    # if session.get("role") != "dosen":
    #     flash("Akses ditolak", "error")
    #     return redirect(url_for("tugas.index"))

    tugas_repo = TugasRepositorySqlite(tugas_db)
    penyerahan_repo = PenyerahanTugasRepositorySqlite(tugas_db)
    penilaian_repo = PenilaianTugasRepositorySqlite(tugas_db)
    biodata_repo = BiodataRepositorySQLite(users_db)

    uc = DaftarPenyerahanTugasUseCase(tugas_repo, penyerahan_repo, penilaian_repo, biodata_repo)
    hasil = uc.execute(id_tugas)

    if not hasil.is_success:
        flash(hasil.message or "Gagal mengambil data penyerahan", "error")
        return redirect(url_for("tugas.index"))

    data = hasil.data
    return render_template(
        "pages/tugas/daftar_penyerahan.html",
        tugas=data["tugas"],
        daftar_penyerahan=data["daftar_penyerahan"],
    )

@tugas_bp.route("/file/<filename>")
def download_tugas_file(filename):
    folder = current_app.config["UPLOAD_FOLDER_TUGAS"]
    return send_from_directory(folder, filename, as_attachment=False)


@tugas_bp.route("/<id_tugas>/penyerahan/<id_penyerahan>/nilai", methods=["POST"])
def beri_nilai(id_tugas, id_penyerahan):
    # if session.get("role") != "dosen":
    #     flash("Akses ditolak", "error")
    #     return redirect(url_for("tugas.index"))

    nilai_str = request.form.get("nilai")
    if nilai_str is None or nilai_str.strip() == "":
        flash("Nilai tidak boleh kosong", "error")
        return redirect(url_for("tugas.daftar_penyerahan", id_tugas=id_tugas))

    try:
        nilai_float = float(nilai_str)
    except ValueError:
        flash("Nilai harus angka", "error")
        return redirect(url_for("tugas.daftar_penyerahan", id_tugas=id_tugas))

    penilaian_repo = PenilaianTugasRepositorySqlite(tugas_db)
    id_service = UuidGeneratorService()

    # cek apakah sudah ada nilai untuk penyerahan ini
    existing = penilaian_repo.get_by_id_penyerahan(id_penyerahan)
    if existing:
        # update nilai yang pertama
        obj = existing[0]
        obj.nilai = nilai_float
        penilaian_repo.update(obj)
        flash("Nilai berhasil diperbarui", "success")
    else:
        # insert baru
        uc_penilaian = TambahPenilaianTugasUseCase(penilaian_repo, id_service)
        penilaian = uc_penilaian.execute(
            nilai=nilai_float,
            id_penyerahan=id_penyerahan,
            id_tugas=id_tugas
        )
        flash("Nilai berhasil disimpan", "success")

    return redirect(url_for("tugas.daftar_penyerahan", id_tugas=id_tugas))

@tugas_bp.route("/<id>/edit", methods=["GET", "POST"])
def edit(id):
    tugas_repo = TugasRepositorySqlite(tugas_db)

    # 🔍 Ambil detail tugas
    detail_uc = DetailTugasUseCase(tugas_repo)
    hasil_detail = detail_uc.execute(id)

    if not hasil_detail.is_success:
        flash("Tugas tidak ditemukan", "error")
        return redirect(url_for("tugas.index"))

    tugas = hasil_detail.data

    # ===== POST (update data) =====
    if request.method == "POST":
        update_uc = UpdateTugasUseCase(tugas_repo)

        hasil_update = update_uc.execute(
            id=id,
            nama_tugas=request.form["nama_tugas"],
            deskripsi=request.form.get("deskripsi"),
            batas_waktu=request.form["batas_waktu"],  # format datetime-local
            id_kelas=tugas.id_kelas,  # jangan ubah kelas lewat edit
        )

        if hasil_update.is_success:
            flash("Tugas berhasil diperbarui", "success")
            return redirect(url_for("tugas.detail_tugas", id=id))

        flash(hasil_update.message or "Gagal memperbarui tugas", "error")

    # ===== GET (tampilkan form) =====
    # supaya bisa masuk ke input type="datetime-local"
    batas_waktu_value = tugas.batas_waktu
    if hasattr(batas_waktu_value, "strftime"):
        batas_waktu_value = batas_waktu_value.strftime("%Y-%m-%dT%H:%M")

    return render_template(
        "pages/tugas/edit.html",
        tugas=tugas,
        batas_waktu_value=batas_waktu_value
    )

@tugas_bp.route("/<id>/detail-tugas", methods=["GET"])
def detail_tugas(id):
    tugas_repo = TugasRepositorySqlite(tugas_db)
    detail_uc = DetailTugasUseCase(tugas_repo)

    hasil_detail = detail_uc.execute(id)
    id_kelas = hasil_detail.data.id_kelas

    context = {}

    # 🔹 Ambil Data Kelas
    kelas_repo = KelasRepositorySqlite(perkuliahan_db)
    kelas = kelas_repo.get_by_id(id_kelas)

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

    # ambil user + role dari session/login kamu
    user_id = session["user_id"]
    role = session["role"]  # "dosen" / "mahasiswa"

    tugas_repo = TugasRepositorySqlite(tugas_db)
    penyerahan_repo = PenyerahanTugasRepositorySqlite(tugas_db)
    penilaian_repo = PenilaianTugasRepositorySqlite(tugas_db)

    uc_list = DaftarTugasKelasUseCase(tugas_repo, penyerahan_repo, penilaian_repo)

    # ===== list tugas =====
    hasil = uc_list.execute(id_kelas=id_kelas, user_id=user_id, role=role)
    context["daftar_tugas"] = hasil.data if hasil.is_success else []
    context["role"] = role
    context["id_kelas"] = id_kelas

    print(hasil.data)

    if not hasil.is_success:
        flash("Tugas tidak ditemukan", "error")
        return redirect(url_for("tugas.index"))

    return render_template(
        "pages/tugas/detail_tugas.html",
        tugas=hasil_detail.data, **context
    )

@tugas_bp.route("/<id>/hapus", methods=["POST"])
def hapus(id):
    tugas_repo = TugasRepositorySqlite(tugas_db)
    penyerahan_repo = PenyerahanTugasRepositorySqlite(tugas_db)
    penilaian_repo = PenilaianTugasRepositorySqlite(tugas_db)

    # 🔎 cek tugas ada atau tidak
    tugas = tugas_repo.get_by_id(id)
    id_kelas = tugas.id_kelas
    if not tugas:
        flash("Tugas tidak ditemukan", "error")
        return redirect(url_for("tugas.index"))

    try:
        # ===== 1️⃣ Ambil semua penyerahan untuk tugas ini
        daftar_penyerahan = penyerahan_repo.get_by_id_tugas(id) or []

        for p in daftar_penyerahan:
            # ===== 2️⃣ Hapus semua penilaian berdasarkan id_penyerahan
            daftar_nilai = penilaian_repo.get_by_id_penyerahan(p.id) or []
            for nilai in daftar_nilai:
                penilaian_repo.delete_by_id(nilai.id)

            # ===== 3️⃣ Hapus penyerahan tugas
            penyerahan_repo.delete_by_id(p.id)

        # ===== 4️⃣ Terakhir hapus tugas
        tugas_repo.delete_by_id(id)

        flash("Tugas beserta seluruh penyerahan dan penilaiannya berhasil dihapus", "success")

    except Exception as e:
        flash(f"Gagal menghapus tugas: {e}", "error")

    return redirect(url_for('tugas.daftar_tugas_kelas', id_kelas=id_kelas))


