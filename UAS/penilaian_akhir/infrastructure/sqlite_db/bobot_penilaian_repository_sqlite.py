from ...domain.entities.entities import BobotPenilaian
from ...domain.repositories.repositories import BobotPenilaian
from .db_settings import get_connection_penilaian
from .mappers import bobot_penilaian_to_dict, bobot_penilaian_from_dict


class BobotPenilaianSqlite(BobotPenilaian):
    def __init__(self, db):
        self.db = db

    def add(self, bobot_penilaian: BobotPenilaian):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        sql = """
        INSERT INTO bobot_penilaian (id, bobot_kehadiran, bobot_tugas, bobot_uts, bobot_uas, id_kelas)
        VALUES (?, ?, ?, ?, ?, ?)
        """
        cur.execute(sql, (bobot_penilaian.id, bobot_penilaian.bobot_kehadiran, bobot_penilaian.bobot_tugas, bobot_penilaian.bobot_uts, bobot_penilaian.bobot_uas, bobot_penilaian.id_kelas))
        conn.commit()
        cur.close()
        conn.close()

    def update(self, bobot_penilaian: BobotPenilaian):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        sql = """
        UPDATE bobot_penilaian SET bobot_kehadiran=?, bobot_tugas=?, bobot_uts=?, bobot_uas=?, id_kelas=?
        WHERE id=?
        """
        cur.execute(sql, (bobot_penilaian.bobot_kehadiran, bobot_penilaian.bobot_tugas, bobot_penilaian.bobot_uts, bobot_penilaian.bobot_uas, bobot_penilaian.id_kelas, bobot_penilaian.id))
        conn.commit()
        cur.close()
        conn.close()

    def delete_by_id(self, id: str):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("DELETE FROM bobot_penilaian WHERE id=?", (id,))
        conn.commit()
        cur.close()
        conn.close()

    def get_all(self):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM bobot_penilaian")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return [bobot_penilaian_from_dict(r) for r in rows]

    def get_by_id(self, id: str):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM bobot_penilaian WHERE id=?", (id,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return bobot_penilaian_from_dict(row) if row else None

    def get_by_id_kelas(self, id_kelas: str):
        conn = get_connection_penilaian()
        cur = conn.cursor()
        cur.execute("SELECT * FROM bobot_penilaian WHERE id_kelas=?", (id_kelas,))
        row = cur.fetchone()
        cur.close()
        conn.close()
        return bobot_penilaian_from_dict(row) if row else None
