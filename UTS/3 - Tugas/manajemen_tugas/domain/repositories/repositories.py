from abc import ABC, abstractmethod
from manajemen_tugas.domain.entities.entities import (
    Tugas,
    PenyerahanTugas,
    PenilaianTugas
)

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
# Tugas
# ------------------------------------------------------
class TugasRepository(BaseRepository):

    @abstractmethod
    def get_by_id_kelas(self, status: str) -> list[Tugas] | None:
        pass

# ------------------------------------------------------
# Penyerahan Tugas
# ------------------------------------------------------
class PenyerahanTugasRepository(BaseRepository):


    @abstractmethod
    def get_by_id_tugas(self, id_tugas: str) -> list[PenyerahanTugas] | None:
        pass
    
    @abstractmethod
    def get_by_id_mahasiswa(self, id_mahasiswa: str) -> list[PenyerahanTugas] | None:
        pass

    @abstractmethod
    def delete_by_id_tugas(self, id_tugas: str): 
        pass


# ------------------------------------------------------
# Penilaian
# ------------------------------------------------------
class PenilaianTugasRepository(BaseRepository):

    @abstractmethod
    def get_by_id_penyerahan(self, id_penyerahan: str) -> list[PenilaianTugas] | None:
        pass
    
    @abstractmethod
    def get_by_id_tugas(self, id_tugas: str) -> list[PenilaianTugas] | None:
        pass

    @abstractmethod
    def delete_by_id_tugas(self, id_tugas: str): 
        pass

    