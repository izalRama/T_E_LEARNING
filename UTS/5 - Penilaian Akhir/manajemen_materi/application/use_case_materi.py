from manajemen_materi.domain.entities.entities import Materi 
from manajemen_materi.domain.repositories.repositories import MateriRepository
from manajemen_materi.domain.services import IdGeneratorService
from manajemen_materi.application.result import Result


class TambahMateriUseCase:
    def __init__(self, repo: MateriRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(self, judul_materi: str, deskripsi_materi: str, dokumen: str, id_matakuliah: str) -> Result:
        id = self.id_gen.generate_id()
        m = Materi(id=id, judul_materi=judul_materi, deskripsi_materi=deskripsi_materi, dokumen=dokumen, id_matakuliah=id_matakuliah)
        self.repo.add(m)
        return Result.ok()

class UpdateMateriUseCase:
    def __init__(self, repo: MateriRepository):
        self.repo = repo

    def execute(self, id: str, judul_materi: str, deskripsi_materi: str, dokumen: str, id_matakuliah: str) -> Result:
        m = Materi(id=id, judul_materi=judul_materi, deskripsi_materi=deskripsi_materi, dokumen=dokumen, id_matakuliah=id_matakuliah)
        self.repo.update(m)
        return Result.ok()

class HapusMateriUseCase:
    def __init__(self, repo: MateriRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()


class DaftarMateriUseCase:
    def __init__(self, repo: MateriRepository):
        self.repo = repo

    def execute(self, id_matakuliah: str) -> Result:
        data = self.repo.get_by_id_matakuliah(id_matakuliah)
        return Result.ok(data)
