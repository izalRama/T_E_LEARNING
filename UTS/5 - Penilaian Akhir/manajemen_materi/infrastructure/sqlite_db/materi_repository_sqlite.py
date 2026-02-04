from ...domain.entities.entities import Materi
from ...domain.repositories.repositories import MateriRepository
from .db_settings import get_connection_materi
from .mappers import materi_from_dict


class MateriRepositorySqlite(MateriRepository):
    def __init__(self, db):
        self.db = db

    def add(self, m: Materi):
        conn = get_connection_materi()
        cur = conn.cursor()
        sql = """
        INSERT INTO materi (id, judul_materi, deskripsi_materi, dokumen, id_matakuliah)
        VALUES (?, ?, ?, ?, ?)
        """
        cur.execute(sql, (m.id, m.judul_materi, m.deskripsi_materi, m.dokumen, m.id_matakuliah))
        conn.commit()
        cur.close()
        conn.close()

    def update(self, m: Materi):
        conn = get_connection_materi()
        cur = conn.cursor()
        sql = """
        UPDATE materi
        SET judul_materi=?, deskripsi_materi=?, dokumen=?, id_matakuliah=?
        WHERE id=?
        """
        cur.execute(sql, (m.judul_materi, m.deskripsi_materi, m.dokumen, m.id_matakuliah, m.id))
        conn.commit()
        cur.close()
        conn.close()

    def delete_by_id(self, id):
        conn = get_connection_materi()
        cur = conn.cursor()
        cur.execute("DELETE FROM materi WHERE id=?", (id,))
        conn.commit()
        cur.close()
        conn.close()

    def get_all(self):
        conn = get_connection_materi()
        cur = conn.cursor()
        cur.execute("SELECT * FROM materi")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [materi_from_dict(r) for r in rows]

    def get_by_id(self, id):
        conn = get_connection_materi()
        cur = conn.cursor()
        cur.execute("SELECT * FROM materi WHERE id=?", (id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return materi_from_dict(row) if row else None

    def get_by_judul_materi(self, judul_materi: str):
        conn = get_connection_materi()
        cur = conn.cursor()
        cur.execute("SELECT * FROM materi WHERE judul_materi=?", (judul_materi,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [materi_from_dict(r) for r in rows]

    def get_by_id_matakuliah(self, id_matakuliah: str):
        conn = get_connection_materi()
        cur = conn.cursor()
        cur.execute("SELECT * FROM materi WHERE id_matakuliah=?", (id_matakuliah,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [materi_from_dict(r) for r in rows]
