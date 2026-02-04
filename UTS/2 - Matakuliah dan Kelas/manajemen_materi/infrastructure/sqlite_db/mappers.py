from manajemen_materi.domain.entities import Materi

def materi_to_dict(materi: Materi) -> dict:
    return {
        "id": materi.id,
        "judul_materi": materi.judul_materi,
        "deskripsi_materi": materi.deskripsi_materi,
        "dokumen": materi.dokumen,
        "id_matakuliah": materi.id_matakuliah
    }
    
def materi_from_dict(materi_dict: dict) -> Materi:
    return Materi(
        id=materi_dict["id"],
        judul_materi=materi_dict["judul_materi"],
        deskripsi_materi=materi_dict["deskripsi_materi"],
        dokumen=materi_dict["dokumen"],
        id_matakuliah=materi_dict["id_matakuliah"]
    )
