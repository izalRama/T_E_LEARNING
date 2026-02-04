from perkuliahan.domain.entities.entities import MahasiswaKelas
from perkuliahan.domain.repositories.repositories import MahasiswaKelasRepository
from perkuliahan.domain.services import IdGeneratorService
from perkuliahan.application.result import Result


class TambahMahasiswaKelasUseCase:
    def __init__(self, repo: MahasiswaKelasRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(self, id_mahasiswa: str, id_kelas: str) -> Result:
        id = self.id_gen.generate_id()
        mk = MahasiswaKelas(id=id, id_mahasiswa=id_mahasiswa, id_kelas=id_kelas)
        self.repo.add(mk)
        return Result.ok()


class HapusMahasiswaKelasUseCase:
    def __init__(self, repo: MahasiswaKelasRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()

class HapusMahasiswaKelasByIdMahasiswaUseCase:
    def __init__(self, repo: MahasiswaKelasRepository):
        self.repo = repo

    def execute(self, id_mahasiswa: str) -> Result:
        self.repo.delete_by_id_mahasiswa(id_mahasiswa)
        return Result.ok()


class DaftarMahasiswaKelasUseCase:
    def __init__(self, mahasiswa_kelas_repo, mahasiswa_repo, kelas_repo, mata_kuliah_repo, dosen_repo):
        self.mahasiswa_kelas_repo = mahasiswa_kelas_repo  # Untuk mengambil data mahasiswa berdasarkan kelas
        self.mahasiswa_repo = mahasiswa_repo  # Untuk mengambil data mahasiswa
        self.kelas_repo = kelas_repo  # Untuk mengambil data kelas
        self.mata_kuliah_repo = mata_kuliah_repo  # Untuk mengambil data mata kuliah
        self.dosen_repo = dosen_repo  # Untuk mengambil data dosen

    def execute(self, id_kelas: str):
        # Ambil data kelas berdasarkan id_kelas
        kelas_data = self.kelas_repo.get_by_id(id_kelas)  # Data kelas dengan id_matakuliah dan id_dosen
        mata_kuliah_data = self.mata_kuliah_repo.get_by_id(kelas_data.id_matakuliah)  # Data mata kuliah berdasarkan id_matakuliah
        dosen_data = self.dosen_repo.get_by_id_user(kelas_data.id_dosen)  # Data dosen berdasarkan id_dosen
        
        # Ambil daftar mahasiswa berdasarkan id_kelas (menggunakan mahasiswa_kelas_repo)
        mahasiswa_ids = self.mahasiswa_kelas_repo.get_by_id_kelas(id_kelas)  # Ambil id_mahasiswa yang terdaftar di kelas ini
        if mahasiswa_ids:
            mahasiswa_data = self.mahasiswa_repo.get_by_id_users(tuple(mahasiswa_ids))  # Ambil data mahasiswa berdasarkan id_user
        else:
            mahasiswa_data = []  # Jika tidak ada mahasiswa, kembalikan daftar kosong
        
        # Menggabungkan data mahasiswa dengan informasi kelas, mata kuliah, dan dosen
        hasil = []
        for mahasiswa in mahasiswa_data:
            hasil.append({
                "id_mahasiswa": mahasiswa.id_user,
                "nama_mahasiswa": mahasiswa.nama_lengkap,
                "id_kelas": kelas_data.id,
                "nama_kelas": kelas_data.nama_kelas,
                "id_matakuliah": mata_kuliah_data.id if mata_kuliah_data else None,
                "nama_matakuliah": mata_kuliah_data.nama_matakuliah if mata_kuliah_data else None,
                "id_dosen": dosen_data.id_user if dosen_data else None,
                "nama_dosen": dosen_data.nama_lengkap if dosen_data else None,
            })

        return Result.ok(hasil)


class HapusMahasiswaKelasByIdKelasUseCase:
    def __init__(self, repo: MahasiswaKelasRepository):
        self.repo = repo

    def execute(self, id_kelas: str) -> Result:
        self.repo.delete_by_id_kelas(id_kelas)
        return Result.ok()