from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import datetime

class UserAccount(BaseModel):
    username: str
    password: str
    role: str
    status: str
    id: str = Field(default=None)

    model_config = {
        "extra": "forbid"  # biar error kalau field salah
    }

class Biodata(BaseModel):
    nama_lengkap: str
    nomor_induk: str
    alamat: str
    nomor_hp: str
    id_user: str
    id: str = Field(default=None)

class MataKuliah(BaseModel):
    kode_matakuliah: str
    nama_matakuliah: str
    sks: int
    semester: int
    id: str = Field(default=None)
    
class Dosen(BaseModel):
    nidn: str
    nama_dosen: str
    no_hp: str
    alamat: str
    id: str = Field(default=None)

class Mahasiswa(BaseModel):
    nim: str
    nama_mahasiswa: str
    no_hp: str
    alamat: str
    id: str = Field(default=None)

class Kelas(BaseModel):
    nama_kelas: str
    id_matakuliah: str
    id_dosen: str
    id: str = Field(default=None)

class MahasiswaKelas(BaseModel):
    id_mahasiswa: str
    id_kelas: str
    id: str = Field(default=None)

class Tugas(BaseModel):
    nama_tugas: str
    deskripsi: Optional[str] = None
    batas_waktu: datetime
    id_kelas: str
    id: str = Field(default=None)


class PenyerahanTugas(BaseModel):
    dokumen: str
    waktu_penyerahan: Optional[datetime] = None
    id_tugas: str
    id_mahasiswa: str
    id: str = Field(default=None)


class PenilaianTugas(BaseModel):
    nilai: int
    id_penyerahan: str
    id_tugas: str
    id: str = Field(default=None)

class Materi(BaseModel):
    judul_materi: str
    deskripsi_materi: str
    dokumen: str
    id_matakuliah: str
    id: Optional[str] = None

class NilaiAkhir(BaseModel):
    kehadiran: int
    rata_tugas: int
    uts: int
    uas: int
    nilai_akhir: float
    grade: str
    id_matakuliah: str
    id_mahasiswa: str
    id: Optional[str] = Field(default=None)

class BobotPenilaian(BaseModel):
    bobot_kehadiran: int
    bobot_tugas: int
    bobot_uts: int
    bobot_uas: int
    id_kelas: str
    id: Optional[str] = Field(default=None)