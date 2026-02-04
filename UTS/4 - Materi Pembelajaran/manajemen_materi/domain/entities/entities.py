from dataclasses import dataclass, field

# ------------------------------------------------------
# Mata Kuliah
# ------------------------------------------------------
@dataclass
class Materi:
    id: str
    judul_materi: str
    deskripsi_materi: str
    dokumen: str 
    id_matakuliah: str

