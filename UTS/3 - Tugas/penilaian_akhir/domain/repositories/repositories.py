from abc import ABC, abstractmethod
from penilaian_akhir.domain.entities import (
    NilaiAkhir,
    BobotPenilaian
)
from penilaian_akhir.domain.entities.entities import BobotPenilaian

# ------------------------------------------------------
# Base Repository
# ------------------------------------------------------
class BaseRepository(ABC):
    @abstractmethod
    def add(self, entity): pass

    @abstractmethod
    def update(self, entity): pass

    @abstractmethod
    def delete_by_id(self, id: str): pass

    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def get_by_id(self, id: str): pass


# ------------------------------------------------------
# NilaiAkhir Repository
# ------------------------------------------------------
class NilaiAkhirRepository(BaseRepository):

    @abstractmethod
    def get_by_id_matakuliah(self, id_matakuliah: str) -> NilaiAkhir | None:
        pass

    @abstractmethod
    def get_by_id_mahasiswa(self, id_mahasiswa: str) -> list[NilaiAkhir] | None:
        pass

    @abstractmethod
    def get_by_mahasiswa_matakuliah(self, id_mahasiswa: str, id_matakuliah: str) -> list[NilaiAkhir] | None:
        pass


# ------------------------------------------------------
# BobotPenilaian Repository
# ------------------------------------------------------
class BobotPenilaianRepository(BaseRepository):

    @abstractmethod
    def get_by_id_kelas(self, id_kelas: str) -> BobotPenilaian | None:
        pass
