from penilaian_akhir.domain.entities.entities import NilaiAkhir
from ...domain.entities.entities import NilaiAkhir
from ...domain.repositories.repositories import NilaiAkhirRepository
from .db_settings import get_connection_penilaian
from .mappers import nilai_akhir_from_dict


class NilaiAkhirRepositorySqlite(NilaiAkhirRepository):
    def __init__(self, db):
        self.db = db

    def add(self, nilai_akhir: NilaiAkhir):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        sql = """
        INSERT INTO nilai_akhir (id, kehadiran, rata_tugas, uts, uas, nilai_akhir, grade, id_matakuliah, id_mahasiswa)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        cur.execute(sql, (nilai_akhir.id, nilai_akhir.kehadiran, nilai_akhir.rata_tugas, nilai_akhir.uts, nilai_akhir.uas, nilai_akhir.nilai_akhir, nilai_akhir.grade, nilai_akhir.id_matakuliah, nilai_akhir.id_mahasiswa))
        conn.commit()
        cur.close()
        conn.close()

    def update(self, nilai_akhir: NilaiAkhir):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        sql = """
        UPDATE nilai_akhir
        SET kehadiran=?, rata_tugas=?, uts=?, uas=?, nilai_akhir=?, grade=?, id_matakuliah=?, id_mahasiswa=?
        WHERE id=?
        """
        cur.execute(sql, (nilai_akhir.kehadiran, nilai_akhir.rata_tugas, nilai_akhir.uts, nilai_akhir.uas, nilai_akhir.nilai_akhir, nilai_akhir.grade, nilai_akhir.id_matakuliah, nilai_akhir.id_mahasiswa, nilai_akhir.id))
        conn.commit()
        cur.close()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("DELETE FROM nilai_akhir WHERE id=?", (id,))
        conn.commit()
        cur.close()
        conn.close()

    def get_all(self):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM nilai_akhir")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [nilai_akhir_from_dict(r) for r in rows]

    def get_by_id(self, id):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM nilai_akhir WHERE id=?", (id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return nilai_akhir_from_dict(row) if row else None

    def get_by_id_matakuliah(self, id_matakuliah: str):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM nilai_akhir WHERE id_matakuliah=?", (id_matakuliah,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [nilai_akhir_from_dict(r) for r in rows]

    def get_by_id_mahasiswa(self, id_mahasiswa: str):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM nilai_akhir WHERE id_mahasiswa=?", (id_mahasiswa,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [nilai_akhir_from_dict(r) for r in rows]
    
    def get_by_mahasiswa_matakuliah(self, id_mahasiswa, id_matakuliah):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("""
            SELECT * FROM nilai_akhir
            WHERE id_mahasiswa=? AND id_matakuliah=?
        """, (id_mahasiswa, id_matakuliah))
        
        row = cur.fetchone()
        cur.close()
        conn.close()

        if row:
            return NilaiAkhir(*row)
        return None

