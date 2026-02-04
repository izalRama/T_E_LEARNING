from penilaian_akhir.domain.entities.entities import NilaiAkhir
from penilaian_akhir.domain.repositories.repositories import NilaiAkhirRepository
from penilaian_akhir.domain.services import IdGeneratorService
from penilaian_akhir.application.result import Result


class TambahNilaiAkhirUseCase:
    def __init__(self, repo: NilaiAkhirRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(
        self,
        kehadiran: float,
        rata_tugas: float,
        uts: float,
        uas: float,
        nilai_akhir: float,
        grade: str,
        id_matakuliah: str,
        id_mahasiswa: str
    ) -> Result:

        id = self.id_gen.generate_id()

        nilai = NilaiAkhir(
            id=id,
            kehadiran=kehadiran,
            rata_tugas=rata_tugas,
            uts=uts,
            uas=uas,
            nilai_akhir=nilai_akhir,
            grade=grade,
            id_matakuliah=id_matakuliah,
            id_mahasiswa=id_mahasiswa
        )

        self.repo.add(nilai)
        return Result.ok()


class UpdateNilaiAkhirUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(
        self,
        id: str,
        kehadiran: float,
        rata_tugas: float,
        uts: float,
        uas: float,
        nilai_akhir: float,
        grade: str,
        id_matakuliah: str,
        id_mahasiswa: str
    ) -> Result:

        nilai = NilaiAkhir(
            id=id,
            kehadiran=kehadiran,
            rata_tugas=rata_tugas,
            uts=uts,
            uas=uas,
            nilai_akhir=nilai_akhir,
            grade=grade,
            id_matakuliah=id_matakuliah,
            id_mahasiswa=id_mahasiswa
        )

        self.repo.update(nilai)
        return Result.ok()



class DeleteNilaiAkhirUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()


class DaftarNilaiAkhirUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(self) -> Result:
        data = self.repo.get_all()
        return Result.ok(data)


class DetailNilaiAkhirUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        nilai = self.repo.get_by_id(id)
        if nilai is None:
            return Result.error("Data nilai tidak ditemukan")
        return Result.ok(nilai)

class NilaiByMatakuliahUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(self, id_matakuliah: str) -> Result:
        data = self.repo.get_by_id_matakuliah(id_matakuliah)
        return Result.ok(data)

class NilaiByMahasiswaUseCase:
    def __init__(self, repo: NilaiAkhirRepository):
        self.repo = repo

    def execute(self, id_mahasiswa: str) -> Result:
        data = self.repo.get_by_id_mahasiswa(id_mahasiswa)
        return Result.ok(data)

class DaftarMahasiswaDenganNilaiUseCase:
    def __init__(self, mk_repo, nilai_repo, mahasiswa_repo):
        self.mk_repo = mk_repo  # Untuk mengambil data mahasiswa kelas
        self.nilai_repo = nilai_repo  # Untuk mengambil data nilai mahasiswa
        self.mahasiswa_repo = mahasiswa_repo  # Untuk mengambil data mahasiswa

    def execute(self, id_kelas: str, id_matakuliah: str):
        # Ambil data mahasiswa kelas berdasarkan id_kelas
        mahasiswa_kelas = self.mk_repo.get_by_kelas(id_kelas)
        
        # Ambil semua nilai berdasarkan id_matakuliah
        semua_nilai = self.nilai_repo.get_by_id_matakuliah(id_matakuliah)

        # Membuat peta nilai berdasarkan id_mahasiswa
        nilai_map = {n.id_mahasiswa: n for n in semua_nilai}

        hasil = []
        for mk in mahasiswa_kelas:
            # Ambil data mahasiswa berdasarkan id_mahasiswa
            mahasiswa = self.mahasiswa_repo.get_by_id_user(mk.id_mahasiswa)  # Ambil data mahasiswa berdasarkan id_mahasiswa

            # Ambil data nilai mahasiswa
            nilai = nilai_map.get(mk.id_mahasiswa)

            # Gabungkan data mahasiswa dengan nilai
            hasil.append({
                "id_mahasiswa": mk.id_mahasiswa,
                "nama_mahasiswa": mahasiswa.nama_lengkap if mahasiswa else None,  # Nama mahasiswa dari data mahasiswa
                "kehadiran": nilai.kehadiran if nilai else None,
                "rata_tugas": nilai.rata_tugas if nilai else None,
                "uts": nilai.uts if nilai else None,
                "uas": nilai.uas if nilai else None,
                "nilai_akhir": nilai.nilai_akhir if nilai else None,
                "grade": nilai.grade if nilai else None,
            })

        return Result.ok(hasil)


# class DaftarMahasiswaDenganNilaiUseCase:
#     def __init__(self, mk_repo, nilai_repo):
#         self.mk_repo = mk_repo
#         self.nilai_repo = nilai_repo

#     def execute(self, id_kelas: str, id_matakuliah: str):
#         mahasiswa_kelas = self.mk_repo.get_by_kelas(id_kelas)
#         semua_nilai = self.nilai_repo.get_by_id_matakuliah(id_matakuliah)

#         nilai_map = {n.id_mahasiswa: n for n in semua_nilai}

#         hasil = []
#         for mk in mahasiswa_kelas:
#             nilai = nilai_map.get(mk.id_mahasiswa)

#             hasil.append({
#                 "id_mahasiswa": mk.id_mahasiswa,
#                 "kehadiran": nilai.kehadiran if nilai else None,
#                 "rata_tugas": nilai.rata_tugas if nilai else None,
#                 "uts": nilai.uts if nilai else None,
#                 "uas": nilai.uas if nilai else None,
#                 "nilai_akhir": nilai.nilai_akhir if nilai else None,
#                 "grade": nilai.grade if nilai else None,
#             })

#         return Result.ok(hasil)
