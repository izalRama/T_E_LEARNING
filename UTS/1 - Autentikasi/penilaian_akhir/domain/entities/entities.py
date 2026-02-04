from dataclasses import dataclass, field


@dataclass
class NilaiAkhir:
    id: str
    kehadiran: int
    rata_tugas: int
    uts: int
    uas: int
    nilai_akhir: float
    grade: str
    id_mahasiswa: str
    id_matakuliah: str

@dataclass
class BobotPenilaian:
    id: str
    bobot_kehadiran: int
    bobot_tugas: int
    bobot_uts: int
    bobot_uas: int
    id_kelas: str