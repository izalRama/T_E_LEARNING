from flask import Blueprint, render_template, request, redirect, url_for, flash, send_from_directory, current_app
from manajemen_materi.domain.entities.entities import Materi
from flask_app.routes.matakuliah_routes import perkuliahan_db
from perkuliahan.infrastructure.sqlite_db.db_settings import get_connection_perkuliahan
from manajemen_materi.infrastructure.sqlite_db.db_settings import get_connection_materi
from ..decorators import hx_required
import os

from flask_app.models import Kelas, MataKuliah, Materi
from flask_app.dto.dto import FilterKelasDTO, FilterMataKuliahDTO

from perkuliahan.application.use_case_kelas import (
    DaftarKelasUseCase,
    FilterKelasUseCase,
    TambahKelasUseCase,
    DetailKelasUseCase,
    UpdateKelasUseCase,
    DeleteKelasUseCase,
)

from perkuliahan.infrastructure.sqlite_db.kelas_repository_sqlite import (
    KelasRepositorySqlite,
)

from perkuliahan.application.use_case_matakuliah import (
    DaftarMataKuliahUseCase,
    FilterMataKuliahUseCase,
)

from perkuliahan.infrastructure.sqlite_db.matakuliah_repository_sqlite import (
    MataKuliahRepositorySqlite,
)

from perkuliahan.infrastructure.uuid.id_services import UuidGeneratorService

perkuliahan_db = get_connection_perkuliahan()

materi_bp = Blueprint("materi", __name__, url_prefix="/materi")

@materi_bp.route("/", methods=["GET"])
def index():
    params = request.args.to_dict()

    if params.get("q"):
        params["nama_matakuliah"] = params["q"]

    dto = FilterMataKuliahDTO(**params)
    filter_data = dto.model_dump(exclude_none=True)

    repo = MataKuliahRepositorySqlite(perkuliahan_db)

    if filter_data:
        use_case = FilterMataKuliahUseCase(repo)
        hasil = use_case.execute(filter=filter_data)
    else:
        use_case = DaftarMataKuliahUseCase(repo)
        hasil = use_case.execute()

    context = {
        "daftar_matakuliah": hasil.data if hasil.is_success else [],
        "params": dto.model_dump()
    }

    if request.headers.get("HX-Request") == "true":
        return render_template("pages/materi/list.html", **context)

    return render_template("pages/materi/index.html", **context)


from manajemen_materi.application.use_case_materi import (
    DaftarMateriUseCase,
    TambahMateriUseCase,
    UpdateMateriUseCase,
    HapusMateriUseCase,
)
from manajemen_materi.infrastructure.sqlite_db.materi_repository_sqlite import (
    MateriRepositorySqlite,
)

materi_db = get_connection_materi()

@materi_bp.route("/<id>/detail", methods=["GET"])
def detail(id):
    context = {}
    repo = MateriRepositorySqlite(materi_db)
    use_case = DaftarMateriUseCase(repo)

    matakuliah_repo = MataKuliahRepositorySqlite(perkuliahan_db)
    matakuliah = matakuliah_repo.get_by_id(id)
    context["matakuliah"] = matakuliah

    hasil = use_case.execute(id_matakuliah=id)

    if hasil.is_success:
        context["daftar_materi"] = hasil.data
    else:
        context["daftar_materi"] = []

    context["id_matakuliah"] = id

    # context = {
    #     "id_matakuliah": id,
    #     "daftar_materi": hasil.data if hasil.is_success else []
    # }

    return render_template("pages/materi/detail.html", **context)


@materi_bp.route("/<id_matakuliah>/tambah-materi", methods=["GET", "POST"])
def tambah_materi(id_matakuliah):
    if request.method == "GET":
        return render_template("pages/materi/tambah.html", id_matakuliah=id_matakuliah)

    # POST
    judul = request.form["judul_materi"]
    deskripsi = request.form["deskripsi_materi"]
    file = request.files["dokumen"]

    # Simpan File
    filename = file.filename
    path = f"flask_app/uploads/materi/{filename}"
    file.save(path)

    repository = MateriRepositorySqlite(materi_db)
    id_service = UuidGeneratorService()

    use_case = TambahMateriUseCase(repository, id_service)
    hasil = use_case.execute(
        judul_materi = judul,
        deskripsi_materi=deskripsi,
        dokumen=filename,
        id_matakuliah=id_matakuliah
    )

    if hasil.is_success:
        flash("Materi berhasil ditambahkan", "success")
        return redirect(url_for("materi.detail", id=id_matakuliah))
    else:
        flash("Gagal menambahkan materi", "error")
        return redirect(request.url)
    
@materi_bp.route("/uploads/materi/<filename>")
def uploaded_file(filename):
    return send_from_directory(
        current_app.config["UPLOAD_FOLDER_MATERI"],
        filename
    )


@materi_bp.route("/materi/<id>/hapus", methods=["POST"])
def hapus_materi(id):
    repo = MateriRepositorySqlite(materi_db)

    # 1️⃣ Ambil data materi dulu
    materi = repo.get_by_id(id)   # pastikan method ini ada

    if not materi:
        flash("Materi tidak ditemukan", "error")
        return redirect(request.referrer)

    # 2️⃣ Hapus file dari folder
    if materi.dokumen:
        file_path = os.path.join(
            current_app.config["UPLOAD_FOLDER_MATERI"],
            materi.dokumen
        )
        if os.path.exists(file_path):
            os.remove(file_path)

    # 3️⃣ Hapus dari database
    use_case = HapusMateriUseCase(repo)
    hasil = use_case.execute(id)

    if hasil.is_success:
        flash("Materi dan dokumen berhasil dihapus", "success")
    else:
        flash("Gagal menghapus materi", "error")

    return redirect(request.referrer)

@materi_bp.route("/materi/<id>/edit", methods=["GET", "POST"])
def edit_materi(id):
    repo = MateriRepositorySqlite(materi_db)

    # 1️⃣ Ambil data materi
    materi = repo.get_by_id(id)
    if not materi:
        flash("Materi tidak ditemukan", "error")
        return redirect(request.referrer or url_for("materi.index"))

    # 2️⃣ GET
    if request.method == "GET":
        return render_template(
            "pages/materi/edit.html",
            materi=materi,
            id_matakuliah=materi.id_matakuliah
        )

    # 3️⃣ POST (Update)
    judul = request.form.get("judul_materi")
    deskripsi = request.form.get("deskripsi_materi")
    id_matakuliah = request.form.get("id_matakuliah")
    file = request.files.get("dokumen")

    filename = materi.dokumen  # default: pakai file lama

    # 4️⃣ Jika upload file baru
    if file and file.filename:
        # hapus file lama (jika ada)
        if materi.dokumen:
            old_path = os.path.join(
                current_app.config["UPLOAD_FOLDER_MATERI"],
                materi.dokumen
            )
            if os.path.exists(old_path):
                os.remove(old_path)

        # simpan file baru
        filename = file.filename
        new_path = os.path.join(
            current_app.config["UPLOAD_FOLDER_MATERI"],
            filename
        )
        file.save(new_path)

    # 5️⃣ Update ke database
    use_case = UpdateMateriUseCase(repo)
    hasil = use_case.execute(
        id=id,
        judul_materi=judul,
        deskripsi_materi=deskripsi,
        dokumen=filename,
        id_matakuliah=id_matakuliah
    )

    # 6️⃣ Response
    if hasil.is_success:
        flash("Materi berhasil diperbarui", "success")
        return redirect(url_for("materi.detail", id=id_matakuliah))
    else:
        flash("Gagal memperbarui materi", "error")
        return redirect(request.url)

