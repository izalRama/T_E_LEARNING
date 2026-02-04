from dataclasses import dataclass, field
from datetime import datetime

# ------------------------------------------------------
# Tugas
# ------------------------------------------------------
@dataclass
class Tugas:
    id: str
    nama_tugas: str
    deskripsi: str | None
    batas_waktu: datetime
    id_kelas: str


# ------------------------------------------------------
# Penyerahan Tugas
# ------------------------------------------------------
@dataclass
class PenyerahanTugas:
    id: str
    dokumen: str
    waktu_penyerahan: datetime | None
    id_tugas: str
    id_mahasiswa: str


# ------------------------------------------------------
# Penilaian
# ------------------------------------------------------
@dataclass
class PenilaianTugas:
    id: str
    nilai: int
    id_penyerahan: str
    id_tugas: str

