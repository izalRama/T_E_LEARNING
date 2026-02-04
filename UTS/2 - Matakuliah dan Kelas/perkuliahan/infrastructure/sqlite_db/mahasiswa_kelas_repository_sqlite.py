from ...domain.entities.entities import MahasiswaKelas
from ...domain.repositories.repositories import MahasiswaKelasRepository
from .db_settings import get_connection_perkuliahan
from .mappers import mahasiswa_kelas_from_dict


class MahasiswaKelasRepositorySqlite(MahasiswaKelasRepository):
    def __init__(self, db):
        self.db = db
        
    def add(self, mk: MahasiswaKelas):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        sql = """
        INSERT INTO mahasiswa_kelas (id, id_mahasiswa, id_kelas)
        VALUES (?, ?, ?)
        """
        cur.execute(sql, (mk.id, mk.id_mahasiswa, mk.id_kelas))
        conn.commit()
        cur.close()
        conn.close()

    def update(self, mk: MahasiswaKelas):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        sql = """
        UPDATE mahasiswa_kelas
        SET id_mahasiswa=?, id_kelas=?
        WHERE id=?
        """
        cur.execute(sql, (mk.id_mahasiswa, mk.id_kelas, mk.id))
        conn.commit()
        cur.close()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("DELETE FROM mahasiswa_kelas WHERE id=?", (id,))
        conn.commit()
        cur.close()
        conn.close()
    
    def delete_by_id_mahasiswa(self, id_mahasiswa):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("DELETE FROM mahasiswa_kelas WHERE id_mahasiswa=?", (id_mahasiswa,))
        conn.commit()
        cur.close()
        conn.close()
    
    def delete_by_id_kelas(self, id_kelas):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("DELETE FROM mahasiswa_kelas WHERE id_kelas=?", (id_kelas,))
        conn.commit()
        cur.close()
        conn.close()

    def get_all(self):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("SELECT * FROM mahasiswa_kelas")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [mahasiswa_kelas_from_dict(r) for r in rows]

    def get_by_id(self, id):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("SELECT * FROM mahasiswa_kelas WHERE id=?", (id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return mahasiswa_kelas_from_dict(row) if row else None

    def get_by_mahasiswa(self, id_mahasiswa: str):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("SELECT * FROM mahasiswa_kelas WHERE id_mahasiswa=?", (id_mahasiswa,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [mahasiswa_kelas_from_dict(r) for r in rows]

    def get_by_kelas(self, id_kelas: str):
        conn = get_connection_perkuliahan()
        cur = conn.cursor()
        cur.execute("SELECT * FROM mahasiswa_kelas WHERE id_kelas=?", (id_kelas,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [mahasiswa_kelas_from_dict(r) for r in rows]
    
    def get_by_id_kelas(self, id_kelas: str) -> list:
        koneksi = get_connection_perkuliahan()
        cursor = koneksi.cursor()
        query = "SELECT id_mahasiswa FROM mahasiswa_kelas WHERE id_kelas = ?"
        cursor.execute(query, (id_kelas,))
        result = cursor.fetchall()
        return [row[0] for row in result]  # Mengembalikan daftar id_mahasiswa
