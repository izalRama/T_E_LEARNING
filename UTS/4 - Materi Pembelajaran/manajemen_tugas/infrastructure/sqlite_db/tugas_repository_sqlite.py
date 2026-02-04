from manajemen_tugas.domain.repositories.repositories import (PenilaianTugasRepository,
    PenyerahanTugasRepository)
from flask_app.models import PenyerahanTugas
from manajemen_tugas.domain.entities.entities import PenilaianTugas
from ...domain.entities.entities import Tugas
from ...domain.repositories.repositories import TugasRepository
from .db_settings import get_connection_tugas
from .mappers import tugas_to_dict, tugas_from_dict, penyerahan_tugas_from_dict, penyerahan_tugas_to_dict, penilaian_tugas_from_dict, penilaian_tugas_to_dict

class TugasRepositorySqlite(TugasRepository):
    def __init__(self, db):
        self.db = db
        
    def add(self, tugas: Tugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "INSERT INTO tugas (id, nama_tugas, deskripsi, batas_waktu, id_kelas) VALUES (?, ?, ?, ?, ?);"
        cursor.execute(sql, (
            tugas.id, 
            tugas.nama_tugas, 
            tugas.deskripsi, 
            tugas.batas_waktu, 
            tugas.id_kelas
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def update(self, tugas: Tugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "UPDATE tugas SET id = ?, nama_tugas = ?, deskripsi = ?, batas_waktu = ?, id_kelas = ? WHERE id = ?;"
        cursor.execute(sql, (
            tugas.id, 
            tugas.nama_tugas, 
            tugas.deskripsi, 
            tugas.batas_waktu, 
            tugas.id_kelas, 
            tugas.id
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def delete_by_id(self, id) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "DELETE FROM tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[Tugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM tugas;"
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [tugas_from_dict(row) for row in rows]
    
    def get_by_id(self, id) -> Tugas:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return tugas_from_dict(row)
    
    def get_by_id_kelas(self, id_kelas) -> list[Tugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM tugas WHERE id_kelas = ?;"
        cursor.execute(sql, (id_kelas,))
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [tugas_from_dict(row) for row in rows]
    
class PenyerahanTugasRepositorySqlite(PenyerahanTugasRepository):
    def __init__(self, db):
        self.db = db
        
    def add(self, penyerahan_tugas: PenyerahanTugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "INSERT INTO penyerahan_tugas (id, dokumen, waktu_penyerahan, id_tugas, id_mahasiswa) VALUES (?, ?, ?, ?, ?);"
        cursor.execute(sql, (
            penyerahan_tugas.id, 
            penyerahan_tugas.dokumen, 
            penyerahan_tugas.waktu_penyerahan, 
            penyerahan_tugas.id_tugas,
            penyerahan_tugas.id_mahasiswa
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def update(self, penyerahan_tugas: PenyerahanTugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "UPDATE penyerahan_tugas SET dokumen = ?, waktu_penyerahan = ?, id_tugas = ?, id_mahasiswa = ? WHERE id = ?;"
        cursor.execute(sql, (
            penyerahan_tugas.dokumen, 
            penyerahan_tugas.waktu_penyerahan, 
            penyerahan_tugas.id_tugas, 
            penyerahan_tugas.id_mahasiswa,
            penyerahan_tugas.id
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def delete_by_id(self, id) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "DELETE FROM penyerahan_tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
    
    def delete_by_id_tugas(self, id_tugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "DELETE FROM penyerahan_tugas WHERE id_tugas = ?;"
        cursor.execute(sql, (id_tugas,))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[PenyerahanTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penyerahan_tugas;"
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penyerahan_tugas_from_dict(row) for row in rows]
    
    def get_by_id(self, id) -> PenyerahanTugas:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penyerahan_tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return penyerahan_tugas_from_dict(row)
    
    def get_by_id_tugas(self, id_tugas) -> list[PenyerahanTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penyerahan_tugas WHERE id_tugas = ?;"
        cursor.execute(sql, (id_tugas,))
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penyerahan_tugas_from_dict(row) for row in rows]
    
    def get_by_id_mahasiswa(self, id_mahasiswa) -> list[PenyerahanTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penyerahan_tugas WHERE id_mahasiswa = ?;"
        cursor.execute(sql, (id_mahasiswa,))
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penyerahan_tugas_from_dict(row) for row in rows]
    
class PenilaianTugasRepositorySqlite(PenilaianTugasRepository):
    def __init__(self, db):
        self.db = db
        
    def add(self, penilaian_tugas: PenilaianTugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "INSERT INTO penilaian_tugas (id, nilai, id_penyerahan, id_tugas) VALUES (?, ?, ?, ?);"
        cursor.execute(sql, (
            penilaian_tugas.id, 
            penilaian_tugas.nilai, 
            penilaian_tugas.id_penyerahan, 
            penilaian_tugas.id_tugas
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def update(self, penilaian_tugas: PenilaianTugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "UPDATE penilaian_tugas SET nilai = ?, id_penyerahan = ?, id_tugas = ? WHERE id = ?;"
        cursor.execute(sql, (
            penilaian_tugas.nilai, 
            penilaian_tugas.id_penyerahan, 
            penilaian_tugas.id_tugas,
            penilaian_tugas.id
            ))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def delete_by_id(self, id) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "DELETE FROM penilaian_tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
    
    def delete_by_id_tugas(self, id_tugas) -> None:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "DELETE FROM penilaian_tugas WHERE id_tugas = ?;"
        cursor.execute(sql, (id_tugas,))
        koneksi.commit()
        
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[PenilaianTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penilaian_tugas;"
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penilaian_tugas_from_dict(row) for row in rows]
    
    def get_by_id(self, id) -> PenilaianTugas:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penilaian_tugas WHERE id = ?;"
        cursor.execute(sql, (id,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return penilaian_tugas_from_dict(row)
    
    def get_by_id_tugas(self, id_tugas) -> list[PenilaianTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penilaian_tugas WHERE id_tugas = ?;"
        cursor.execute(sql, (id_tugas,))
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penilaian_tugas_from_dict(row) for row in rows]
    
    def get_by_id_penyerahan(self, id_penyerahan) -> list[PenilaianTugas]:
        koneksi = get_connection_tugas()
        cursor = koneksi.cursor()
        sql = "SELECT * FROM penilaian_tugas WHERE id_penyerahan = ?;"
        cursor.execute(sql, (id_penyerahan,))
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [penilaian_tugas_from_dict(row) for row in rows]