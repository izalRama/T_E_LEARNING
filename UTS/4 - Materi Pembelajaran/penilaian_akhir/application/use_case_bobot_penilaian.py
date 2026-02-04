from penilaian_akhir.domain.entities.entities import BobotPenilaian
from penilaian_akhir.domain.repositories.repositories import BobotPenilaianRepository
from penilaian_akhir.domain.services import IdGeneratorService
from penilaian_akhir.application.result import Result


class TambahBobotPenilaianUseCase:
    def __init__(self, repo: BobotPenilaianRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(
        self,
        bobot_kehadiran: float,
        bobot_tugas: float,
        bobot_uts: float,
        bobot_uas: float,
        id_kelas: str
    ) -> Result:

        # Validasi total bobot = 100
        total = bobot_kehadiran + bobot_tugas + bobot_uts + bobot_uas
        if total != 100:
            return Result.error("Total bobot harus 100%")

        # Cek apakah kelas sudah punya bobot
        existing = self.repo.get_by_id_kelas(id_kelas)
        if existing:
            return Result.error("Bobot untuk kelas ini sudah ada")

        id = self.id_gen.generate_id()

        bobot = BobotPenilaian(
            id=id,
            bobot_kehadiran=bobot_kehadiran,
            bobot_tugas=bobot_tugas,
            bobot_uts=bobot_uts,
            bobot_uas=bobot_uas,
            id_kelas=id_kelas
        )

        self.repo.add(bobot)
        return Result.ok()


class UpdateBobotPenilaianUseCase:
    def __init__(self, repo: BobotPenilaianRepository):
        self.repo = repo

    def execute(
        self,
        id: str,
        bobot_kehadiran: float,
        bobot_tugas: float,
        bobot_uts: float,
        bobot_uas: float,
        id_kelas: str
    ) -> Result:

        total = bobot_kehadiran + bobot_tugas + bobot_uts + bobot_uas
        if total != 100:
            return Result.error("Total bobot harus 100%")

        bobot = BobotPenilaian(
            id=id,
            bobot_kehadiran=bobot_kehadiran,
            bobot_tugas=bobot_tugas,
            bobot_uts=bobot_uts,
            bobot_uas=bobot_uas,
            id_kelas=id_kelas
        )

        self.repo.update(bobot)
        return Result.ok()

class DeleteBobotPenilaianUseCase:
    def __init__(self, repo: BobotPenilaianRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()

class DaftarBobotPenilaianUseCase:
    def __init__(self, repo: BobotPenilaianRepository):
        self.repo = repo

    def execute(self) -> Result:
        data = self.repo.get_all()
        return Result.ok(data)


class DetailBobotPenilaianUseCase:
    def __init__(self, repo: BobotPenilaianRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        bobot = self.repo.get_by_id(id)
        if bobot is None:
            return Result.error("Bobot tidak ditemukan")
        return Result.ok(bobot)

class BobotByKelasUseCase:
    def __init__(self, repo: BobotPenilaianRepository):
        self.repo = repo

    def execute(self, id_kelas: str) -> Result:
        bobot = self.repo.get_by_id_kelas(id_kelas)
        if bobot is None:
            return Result.error("Bobot kelas belum diatur")
        return Result.ok(bobot)

