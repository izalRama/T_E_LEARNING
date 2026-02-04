from flask_app.models import PenilaianTugas, PenyerahanTugas
from manajemen_tugas.domain.repositories.repositories import (PenilaianTugasRepository,
    PenyerahanTugasRepository)
from ..domain.entities.entities import Tugas
from ..domain.services import IdGeneratorService
from ..domain.repositories.repositories import TugasRepository
from ..application.result import Result
from datetime import datetime

class TambahTugasUseCase:
    def __init__(
        self,
        tugas_repository: TugasRepository,
        id_generator_service: IdGeneratorService,
    ):
        self.tugas_repository = tugas_repository
        self.id_generator_service = id_generator_service

    def execute(
        self, 
        nama_tugas: str, 
        deskripsi: str, 
        batas_waktu: str,  
        id_kelas: str
    ) -> Result:
        id = self.id_generator_service.generate_id()
        tugas = Tugas(
            id=id, 
            nama_tugas=nama_tugas, 
            deskripsi=deskripsi, 
            batas_waktu=datetime.fromisoformat(batas_waktu), 
            id_kelas=id_kelas
        )
        hasil = self.tugas_repository.add(tugas)
        return Result.ok()


class UpdateTugasUseCase:
    def __init__(self, tugas_repository: TugasRepository):
        self.tugas_repository = tugas_repository

    def execute(
        self, 
        id: str, 
        nama_tugas: str, 
        deskripsi: str, 
        batas_waktu: str, 
        id_kelas: str
    ) -> Result:
        tugas = Tugas(
            id=id, 
            nama_tugas=nama_tugas, 
            deskripsi=deskripsi, 
            batas_waktu=datetime.fromisoformat(batas_waktu),
            id_kelas=id_kelas
        )
        hasil = self.tugas_repository.update(tugas)
        return Result.ok()
    
class TambahPenyerahanTugasUseCase:
    def __init__(
        self,
        penyerahan_tugas_repository: PenyerahanTugasRepository,
        id_generator_service: IdGeneratorService,
    ):
        self.penyerahan_tugas = penyerahan_tugas_repository
        self.id_generator_service = id_generator_service

    def execute(
        self, 
        dokumen: str, 
        waktu_penyerahan: str, 
        id_tugas: str,  
        id_mahasiswa: str
    ) -> Result:
        id = self.id_generator_service.generate_id()
        penyerahan_tugas = PenyerahanTugas(
            id=id, 
            dokumen=dokumen, 
            waktu_penyerahan=datetime.fromisoformat(waktu_penyerahan), 
            id_tugas=id_tugas, 
            id_mahasiswa=id_mahasiswa
        )
        hasil = self.penyerahan_tugas.add(penyerahan_tugas)
        return Result.ok()


class UpdatePenyerahanTugasUseCase:
    def __init__(self, penyerahan_tugas: PenyerahanTugasRepository):
        self.penyerahan_tugas = penyerahan_tugas

    def execute(
        self, 
        id: str, 
        dokumen: str, 
        waktu_penyerahan: str, 
        id_tugas: str, 
        id_mahasiswa: str
    ) -> Result:
        penyerahan_tugas = PenyerahanTugas(
            id=id, 
            dokumen=dokumen, 
            waktu_penyerahan=datetime.fromisoformat(waktu_penyerahan),
            id_tugas=id_tugas, 
            id_mahasiswa=id_mahasiswa
        )
        hasil = self.penyerahan_tugas.update(penyerahan_tugas)
        return Result.ok() 

class TambahPenilaianTugasUseCase:
    def __init__(
        self,
        penilaian_tugas_repository: PenilaianTugasRepository,
        id_generator_service: IdGeneratorService,
    ):
        self.penilaian_tugas_repository = penilaian_tugas_repository
        self.id_generator_service = id_generator_service

    def execute(
        self, 
        nilai: int, 
        id_penyerahan: str, 
        id_tugas: str
    ) -> Result:
        id = self.id_generator_service.generate_id()
        tugas = PenilaianTugas(
            id=id, 
            nilai=nilai, 
            id_penyerahan=id_penyerahan,  
            id_tugas=id_tugas
        )
        hasil = self.penilaian_tugas_repository.add(tugas)
        return Result.ok()


class UpdatePenilaianTugasUseCase:
    def __init__(self, penilaian_tugas_repository: TugasRepository):
        self.penilaian_tugas_repository = penilaian_tugas_repository

    def execute(
        self, 
        id: str, 
        nilai: int, 
        id_penyerahan: str, 
        id_tugas: str
    ) -> Result:
        tugas = PenilaianTugas(
            id=id, 
            nilai=nilai, 
            id_penyerahan=id_penyerahan, 
            id_tugas=id_tugas
        )
        hasil = self.penilaian_tugas_repository.update(tugas)
        return Result.ok()   
    
class DeleteTugasUseCase:
    def __init__(self, tugas_repository: TugasRepository):
        self.tugas_repository = tugas_repository

    def execute(self, id: str) -> Result:
        hasil = self.tugas_repository.delete_by_id(id)
        return Result.ok()


class DaftarTugasUseCase:
    def __init__(self, tugas_repository: TugasRepository):
        self.tugas_repository = tugas_repository

    def execute(self) -> Result:
        daftar_tugas = self.tugas_repository.get_all()
        return Result.ok(daftar_tugas)
    
class DaftarTugasKelasUseCase:
    def __init__(self, tugas_repo, penyerahan_repo, penilaian_repo):
        self.tugas_repo = tugas_repo
        self.penyerahan_repo = penyerahan_repo
        self.penilaian_repo = penilaian_repo

    def execute(self, id_kelas: str, user_id: str, role: str):
        daftar_tugas = self.tugas_repo.get_by_id_kelas(id_kelas)

        # ===== mode mahasiswa: butuh status submit per tugas =====
        penyerahan_map = {}
        nilai_map = {}

        if role == "mahasiswa":
            penyerahan_list = self.penyerahan_repo.get_by_id_mahasiswa(user_id)

            # map submission per tugas (ambil yang terakhir jika ada)
            for p in penyerahan_list:
                penyerahan_map[p.id_tugas] = p

            # map nilai per id_penyerahan
            for id_tugas, p in penyerahan_map.items():
                nilai_list = self.penilaian_repo.get_by_id_penyerahan(p.id)
                nilai_map[p.id] = nilai_list[0] if nilai_list else None

        # ===== mode dosen: (opsional) tampilkan jumlah penyerahan per tugas =====
        jumlah_penyerahan_map = {}
        if role == "dosen":
            # ambil penyerahan per tugas (agak berat kalau banyak tugas)
            # kalau performa masalah, kamu bisa bikin method repo: count_by_id_tugas
            for t in daftar_tugas:
                jumlah_penyerahan_map[t.id] = len(self.penyerahan_repo.get_by_id_tugas(t.id))

        hasil = []
        for t in daftar_tugas:
            row = {
                "id_tugas": t.id,
                "nama_tugas": t.nama_tugas,
                "deskripsi": t.deskripsi,
                "batas_waktu": t.batas_waktu,
                "id_kelas": t.id_kelas,
            }

            if role == "mahasiswa":
                p = penyerahan_map.get(t.id)
                nilai_obj = nilai_map.get(p.id) if p else None
                row.update({
                    "sudah_mengumpulkan": True if p else False,
                    "id_penyerahan": p.id if p else None,
                    "dokumen": p.dokumen if p else None,
                    "waktu_penyerahan": p.waktu_penyerahan if p else None,
                    "nilai": getattr(nilai_obj, "nilai", None) if nilai_obj else None,
                })

            if role == "dosen":
                row.update({
                    "jumlah_penyerahan": jumlah_penyerahan_map.get(t.id, 0),
                })

            hasil.append(row)

        return Result.ok(hasil)

class DaftarPenyerahanTugasUseCase:
    def __init__(self, tugas_repo, penyerahan_repo, penilaian_repo, biodata_repo):
        self.tugas_repo = tugas_repo
        self.penyerahan_repo = penyerahan_repo
        self.penilaian_repo = penilaian_repo
        self.biodata_repo = biodata_repo

    def execute(self, id_tugas: str):
        tugas = self.tugas_repo.get_by_id(id_tugas)
        if not tugas:
            return Result.fail("Tugas tidak ditemukan")

        daftar_penyerahan = self.penyerahan_repo.get_by_id_tugas(id_tugas)

        # map nilai per id_penyerahan
        nilai_map = {}
        for p in daftar_penyerahan:
            nilai_list = self.penilaian_repo.get_by_id_penyerahan(p.id)
            nilai_map[p.id] = nilai_list[0] if nilai_list else None

        hasil = []
        for p in daftar_penyerahan:
            bio = self.biodata_repo.get_by_id_user(p.id_mahasiswa)
            nilai_obj = nilai_map.get(p.id)

            hasil.append({
                "id_penyerahan": p.id,
                "id_mahasiswa": p.id_mahasiswa,
                "nama_mahasiswa": bio.nama_lengkap if bio else "(nama tidak ditemukan)",
                "dokumen": p.dokumen,
                "waktu_penyerahan": p.waktu_penyerahan,
                "nilai": getattr(nilai_obj, "nilai", None) if nilai_obj else None,
                "id_penilaian": getattr(nilai_obj, "id", None) if nilai_obj else None,
            })

        payload = {
            "tugas": tugas,
            "daftar_penyerahan": hasil
        }
        return Result.ok(payload)

class DetailTugasUseCase:
    def __init__(self, tugas_repository: TugasRepository):
        self.tugas_repository = tugas_repository

    def execute(self, id: str) -> Result:
        tugas = self.tugas_repository.get_by_id(id)
        if tugas is None:
            return Result.error("Tugas tidak ditemukan")
        return Result.ok(tugas)
    