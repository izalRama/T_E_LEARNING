from penilaian_akhir.domain.entities import NilaiAkhir, BobotPenilaian

def nilai_akhir_to_dict(nilai_akhir: NilaiAkhir) -> dict:
    return {
        "id": nilai_akhir.id,
        "kehadiran": nilai_akhir.kehadiran,
        "rata_tugas": nilai_akhir.rata_tugas,
        "uts": nilai_akhir.uts,
        "uas": nilai_akhir.uas,
        "nilai_akhir": nilai_akhir.nilai_akhir,
        "grade": nilai_akhir.grade,
        "id_matakuliah": nilai_akhir.id_matakuliah,
        "id_mahasiswa": nilai_akhir.id_mahasiswa
    }
    
def nilai_akhir_from_dict(nilai_akhir_dict: dict) -> NilaiAkhir:
    return NilaiAkhir(
        id=nilai_akhir_dict["id"],
        kehadiran=nilai_akhir_dict["kehadiran"],
        rata_tugas=nilai_akhir_dict["rata_tugas"],
        uts=nilai_akhir_dict["uts"],
        uas=nilai_akhir_dict["uas"],
        nilai_akhir=nilai_akhir_dict["nilai_akhir"],
        grade=nilai_akhir_dict["grade"],
        id_matakuliah=nilai_akhir_dict["id_matakuliah"],
        id_mahasiswa=nilai_akhir_dict["id_mahasiswa"]
    )

def bobot_penilaian_to_dict(bobot_penilaian: BobotPenilaian) -> dict:
    return {
        "id": bobot_penilaian.id,
        "bobot_kehadiran": bobot_penilaian.bobot_kehadiran,
        "bobot_tugas": bobot_penilaian.bobot_tugas,
        "bobot_uts": bobot_penilaian.bobot_uts,
        "bobot_uas": bobot_penilaian.bobot_uas,
        "id_kelas": bobot_penilaian.id_kelas
    }
    
def bobot_penilaian_from_dict(bobot_penilaian_dict: dict) -> BobotPenilaian:
    return BobotPenilaian(
        id=bobot_penilaian_dict["id"],
        bobot_kehadiran=bobot_penilaian_dict["bobot_kehadiran"],
        bobot_tugas=bobot_penilaian_dict["bobot_tugas"],
        bobot_uts=bobot_penilaian_dict["bobot_uts"],
        bobot_uas=bobot_penilaian_dict["bobot_uas"],
        id_kelas=bobot_penilaian_dict["id_kelas"]
    )