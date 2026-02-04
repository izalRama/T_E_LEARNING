from manajemen_tugas.domain.entities.entities import (
    Tugas, PenyerahanTugas, PenilaianTugas
)
from datetime import datetime

def tugas_to_dict(t: Tugas) -> dict:
    return {
        "id": t.id,
        "nama_tugas": t.nama_tugas,
        "deskripsi": t.deskripsi,
        "batas_waktu": t.batas_waktu,
        "id_kelas": t.id_kelas
    }

def tugas_from_dict(d: dict) -> Tugas:
    return Tugas(
        id=d["id"],
        nama_tugas=d["nama_tugas"],
        deskripsi=d["deskripsi"],
        batas_waktu=d["batas_waktu"],
        id_kelas=d["id_kelas"]
    )

def penyerahan_tugas_to_dict(p: PenyerahanTugas) -> dict:
    return {
        "id": p.id,
        "dokumen": p.dokumen,
        "waktu_penyerahan": p.waktu_penyerahan,
        "id_tugas": p.id_tugas,
        "id_mahasiswa": p.id_mahasiswa
    }

def penyerahan_tugas_from_dict(row) -> PenyerahanTugas:
    if row is None:
        return None

    return PenyerahanTugas(
        id=row["id"],
        dokumen=row["dokumen"],
        waktu_penyerahan=datetime.fromisoformat(row["waktu_penyerahan"])
        if row["waktu_penyerahan"] else None,
        id_tugas=row["id_tugas"],
        id_mahasiswa=row["id_mahasiswa"]
    )

def penilaian_tugas_to_dict(p: PenilaianTugas) -> dict:
    return {
        "id": p.id,
        "nilai": p.nilai,
        "id_penyerahan": p.id_penyerahan,
        "id_tugas": p.id_tugas
    }

def penilaian_tugas_from_dict(d: dict) -> PenilaianTugas:
    return PenilaianTugas(
        id=d["id"],
        nilai=d["nilai"],
        id_penyerahan=d["id_penyerahan"],
        id_tugas=d["id_tugas"]
    )

