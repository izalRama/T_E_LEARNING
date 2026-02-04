from abc import ABC, abstractmethod
from manajemen_materi.domain.entities import (
    Materi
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
# Materi Repository
# ------------------------------------------------------
class MateriRepository(BaseRepository):

    @abstractmethod
    def get_by_judul_materi(self, judul_materi: str) -> Materi | None:
        pass

    @abstractmethod
    def get_by_id_matakuliah(self, id_matakuliah: str) -> list[Materi] | None:
        pass

