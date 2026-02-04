from perkuliahan.domain.entities.entities import Kelas
from perkuliahan.domain.repositories.repositories import KelasRepository
from perkuliahan.domain.services import IdGeneratorService
from perkuliahan.application.result import Result


class TambahKelasUseCase:
    def __init__(self, repo: KelasRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(self, nama_kelas: str, id_matakuliah: str, id_dosen: str) -> Result:
        id = self.id_gen.generate_id()
        kelas = Kelas(id=id, nama_kelas=nama_kelas, id_matakuliah=id_matakuliah, id_dosen=id_dosen)
        self.repo.add(kelas)
        return Result.ok()


class UpdateKelasUseCase:
    def __init__(self, repo: KelasRepository):
        self.repo = repo

    def execute(self, id: str, nama_kelas: str, id_matakuliah: str, id_dosen: str) -> Result:
        kelas = Kelas(id=id, nama_kelas=nama_kelas, id_matakuliah=id_matakuliah, id_dosen=id_dosen)
        self.repo.update(kelas)
        return Result.ok()


class DeleteKelasUseCase:
    def __init__(self, repo: KelasRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()


class DaftarKelasUseCase:
    def __init__(self, repo: KelasRepository):
        self.repo = repo

    def execute(self) -> Result:
        data = self.repo.get_all()
        return Result.ok(data)

# class DaftarKelasDosenUseCase:
#     def __init__(self, kelas_repo, mata_kuliah_repo, dosen_repo):
#         self.kelas_repo = kelas_repo  # Untuk mengambil data kelas dan mata kuliah
#         self.mata_kuliah_repo = mata_kuliah_repo  # Untuk mengambil data mata kuliah
#         self.dosen_repo = dosen_repo  # Untuk mengambil data dosen

#     def execute(self):
#         # Ambil data kelas dan mata kuliah
#         kelas_data = self.kelas_repo.get_all()  # Data kelas dengan id_matakuliah dan id_dosen
#         mata_kuliah_data = self.mata_kuliah_repo.get_all()  # Data mata kuliah berdasarkan id_matakuliah
        
#         # Ambil data dosen berdasarkan id_dosen
#         dosen_ids = tuple([kelas.id_dosen for kelas in kelas_data] ) # Ambil semua id_dosen dari data kelas
#         dosen_data = self.dosen_repo.get_by_id_users(dosen_ids)  # Ambil data dosen berdasarkan id_dosen
        
#         # Membuat map dosen untuk pencarian lebih cepat
#         dosen_map = {dosen.id_user: dosen for dosen in dosen_data}

#         hasil = []
#         for kelas in kelas_data:
#             mata_kuliah = next((mk for mk in mata_kuliah_data if mk.id == kelas.id_matakuliah), None)
#             dosen = dosen_map.get(kelas.id_dosen)

#             hasil.append({
#                 "id_kelas": kelas.id,
#                 "nama_kelas": kelas.nama_kelas,
#                 "id_matakuliah": mata_kuliah.id if mata_kuliah else None,
#                 "nama_matakuliah": mata_kuliah.nama_matakuliah if mata_kuliah else None,
#                 "id_dosen": dosen.id_user if dosen else None,
#                 "nama_dosen": dosen.nama_lengkap if dosen else None,
#             })

#         return Result.ok(hasil)

class DaftarKelasDosenUseCase:
    def __init__(self, kelas_repo, mata_kuliah_repo, dosen_repo, mahasiswa_kelas_repo=None):
        self.kelas_repo = kelas_repo
        self.mata_kuliah_repo = mata_kuliah_repo
        self.dosen_repo = dosen_repo
        self.mahasiswa_kelas_repo = mahasiswa_kelas_repo  # opsional

    def execute(self, user_id: str = None, role: str = None):

        # ===== FILTER DATA KELAS =====
        if role == "dosen" and user_id:
            kelas_data = self.kelas_repo.get_by_dosen(user_id)

        elif role == "mahasiswa" and user_id and self.mahasiswa_kelas_repo:
            relasi = self.mahasiswa_kelas_repo.get_by_mahasiswa(user_id)
            kelas_ids = [r.id_kelas for r in relasi]
            kelas_data = [self.kelas_repo.get_by_id(kid) for kid in kelas_ids]

        else:
            kelas_data = self.kelas_repo.get_all()

        # ===== Ambil semua mata kuliah =====
        mata_kuliah_data = self.mata_kuliah_repo.get_all()

        # ===== Ambil dosen sesuai kelas yang tampil saja =====
        dosen_ids = tuple(set(k.id_dosen for k in kelas_data if k))
        dosen_data = self.dosen_repo.get_by_id_users(dosen_ids) if dosen_ids else []
        dosen_map = {dosen.id_user: dosen for dosen in dosen_data}

        hasil = []
        for kelas in kelas_data:
            if not kelas:
                continue

            mata_kuliah = next((mk for mk in mata_kuliah_data if mk.id == kelas.id_matakuliah), None)
            dosen = dosen_map.get(kelas.id_dosen)

            hasil.append({
                "id_kelas": kelas.id,
                "nama_kelas": kelas.nama_kelas,
                "id_matakuliah": mata_kuliah.id if mata_kuliah else None,
                "nama_matakuliah": mata_kuliah.nama_matakuliah if mata_kuliah else None,
                "id_dosen": dosen.id_user if dosen else None,
                "nama_dosen": dosen.nama_lengkap if dosen else None,
            })

        return Result.ok(hasil)

class DaftarKelasByUserUseCase:
    def __init__(self, kelas_repo, mahasiswa_kelas_repo, matakuliah_repo, dosen_repo):
        self.kelas_repo = kelas_repo
        self.mahasiswa_kelas_repo = mahasiswa_kelas_repo
        self.matakuliah_repo = matakuliah_repo
        self.dosen_repo = dosen_repo

    def execute(self, user_id: str, role: str):
        hasil = []

        # ===== DOSEN =====
        if role == "dosen":
            daftar_kelas = self.kelas_repo.get_by_id_dosen(user_id)

        # ===== MAHASISWA =====
        elif role == "mahasiswa":
            relasi = self.mahasiswa_kelas_repo.get_by_mahasiswa(user_id)
            daftar_kelas = [self.kelas_repo.get_by_id(r.id_kelas) for r in relasi]

        else:
            return Result.ok([])

        for k in daftar_kelas:
            if not k:
                continue

            mk = self.matakuliah_repo.get_by_id(k.id_matakuliah)
            dosen = self.dosen_repo.get_by_id_user(k.id_dosen)

            hasil.append({
                "id_kelas": k.id,
                "nama_kelas": k.nama_kelas,
                "nama_matakuliah": mk.nama_matakuliah if mk else "-",
                "nama_dosen": dosen.nama_lengkap if dosen else "-"
            })

        return Result.ok(hasil)

class DetailKelasUseCase:
    def __init__(self, kelas_repo, mata_kuliah_repo, dosen_repo):
        self.kelas_repo = kelas_repo
        self.mata_kuliah_repo = mata_kuliah_repo
        self.dosen_repo = dosen_repo

    def execute(self, id: str) -> Result:
        # Ambil kelas (bisa 1 objek atau list)
        kelas_data = self.kelas_repo.get_by_id(id)

        # Normalisasi ke list
        if not kelas_data:
            return Result.ok([])

        if not isinstance(kelas_data, (list, tuple)):
            kelas_list = [kelas_data]
        else:
            kelas_list = list(kelas_data)

        # Ambil semua mata kuliah sekali, bikin map biar cepat
        mata_kuliah_list = self.mata_kuliah_repo.get_all() or []
        mata_kuliah_map = {mk.id: mk for mk in mata_kuliah_list}

        # Kumpulkan id_dosen unik
        dosen_ids = sorted({k.id_dosen for k in kelas_list if getattr(k, "id_dosen", None)})

        # Jika tidak ada dosen_ids, jangan query IN ()
        dosen_map = {}
        if dosen_ids:
            dosen_data = self.dosen_repo.get_by_id_users(tuple(dosen_ids)) or []
            dosen_map = {d.id_user: d for d in dosen_data}

        hasil = []
        for k in kelas_list:
            mk = mata_kuliah_map.get(getattr(k, "id_matakuliah", None))
            dosen = dosen_map.get(getattr(k, "id_dosen", None))

            hasil.append({
                "id_kelas": k.id,
                "nama_kelas": k.nama_kelas,
                "id_matakuliah": mk.id if mk else None,
                "nama_matakuliah": mk.nama_matakuliah if mk else None,
                "id_dosen": dosen.id_user if dosen else None,
                "nama_dosen": dosen.nama_lengkap if dosen else None,
            })

        return Result.ok(hasil)

    
class CariKelasUseCase:
    def __init__(self, kelas_repository: KelasRepository):
        self.repo = kelas_repository

    def execute(self, keyword: str) -> Result:
        kelas = self.repo.get_by_nama(keyword)
        if kelas is None:
            return Result.error("Kelas tidak ditemukan")
        return Result.ok(kelas)
    
class FilterKelasUseCase:
    def __init__(self, kelas_repository: KelasRepository):
        self.kelas_repository = kelas_repository

    def execute(self, filter: dict) -> Result:
        daftar_kelas = self.kelas_repository.get_by_filter(filter)
        
        # Jika tidak ada hasil, tetap OK tapi kirim list kosong
        if not daftar_kelas:
            return Result.ok([])

        return Result.ok(daftar_kelas)
