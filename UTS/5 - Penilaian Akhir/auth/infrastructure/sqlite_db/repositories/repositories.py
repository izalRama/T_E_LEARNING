from auth.domain.entities.entities import (Biodata, PasswordUserAccount, StatusUserAccount, User,
    UserAccount, UsernameUserAccount)
from auth.domain.repositories.repositories import UserRepository, UserAccountRepository, BiodataRepository

from ..mappers import user_to_dict, user_from_dict, user_account_from_dict, user_account_to_dict, biodata_from_dict, biodata_to_dict

from ..db_settings import get_connection_users

class UserRepositorySQLite(UserRepository):
    def __init__(self):
        pass
    
    def add(self, user: User) -> User:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("INSERT INTO users (id, username, password, peran) VALUES (?, ?, ?, ?)", (user.id, user.username, user.password, user.peran))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user
    
    def update(self, user: User) -> User:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE users SET username=?, password=?, peran=? WHERE id=?", (user.username, user.password, user.peran, user.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user
    
    def delete_by_id(self, id: str) -> None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("DELETE FROM users WHERE id=?", (id,))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[User]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM users")
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [user_from_dict(row) for row in rows]
    
    def get_by_id(self, id: str) -> User | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM users WHERE id=?", (id,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else user_from_dict(row)

    def get_by_username(self, username: str) -> User | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM users WHERE username=?", (username,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else user_from_dict(row)
    
class UserAccountRepositorySQLite(UserAccountRepository):
    def __init__(self, db):
        self.db = db
    
    def add(self, user_account: UserAccount) -> UserAccount:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            "INSERT INTO user_account (id, username, password, role, status) VALUES (?, ?, ?, ?, ?)", 
            (
                user_account.id, 
                user_account.username, 
                user_account.password, 
                user_account.role, 
                user_account.status
            )
        )
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user_account
    
    def update(self, user_account: UserAccount) -> UserAccount:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE user_account SET username=?, password=?, role=?, status=? WHERE id=?", (user_account.username, user_account.password, user_account.role, user_account.status, user_account.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user_account
    
    def update_username(self, user_account: UsernameUserAccount) -> UsernameUserAccount:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE user_account SET username=? WHERE id=?", (user_account.username, user_account.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user_account
    
    def update_password(self, user_account: PasswordUserAccount) -> PasswordUserAccount:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE user_account SET password=? WHERE id=?", (user_account.password, user_account.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user_account
    
    def update_status(self, user_account: StatusUserAccount) -> StatusUserAccount:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE user_account SET status=? WHERE id=?", (user_account.status, user_account.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return user_account
    
    def delete_by_id(self, id: str) -> None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("DELETE FROM user_account WHERE id=?", (id,))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[UserAccount]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM user_account")
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [user_account_from_dict(row) for row in rows]
    
    def get_dosen(self) -> list[UserAccount]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            """
            SELECT * 
            FROM user_account
            WHERE role='dosen' and status='active'
            """
            )
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [user_account_from_dict(row) for row in rows]
    
    def get_registered(self) -> list[UserAccount]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            """
            SELECT * 
            FROM user_account
            WHERE status='inactive'
            """
            )
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [user_account_from_dict(row) for row in rows]
    
    def get_mahasiswa(self) -> list[UserAccount]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            """
            SELECT * 
            FROM user_account
            WHERE role='mahasiswa' and status='active'
            """
            )
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [user_account_from_dict(row) for row in rows]
    
    def get_by_id(self, id: str) -> UserAccount | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            "SELECT * FROM user_account WHERE id=?", 
            (id,)
            )
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else user_account_from_dict(row)

    def get_by_username(self, username: str) -> UserAccount | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            """
            SELECT * FROM user_account WHERE username=? and status='active'
            """, (username,))
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else user_account_from_dict(row)
    
class BiodataRepositorySQLite(BiodataRepository):
    def __init__(self, db):
        self.db = db
    
    def add(self, biodata: Biodata) -> Biodata:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            "INSERT INTO biodata (id, nama_lengkap, nomor_induk, alamat, nomor_hp, id_user) VALUES (?, ?, ?, ?, ?, ?)", 
            (
                biodata.id, 
                biodata.nama_lengkap, 
                biodata.nomor_induk, 
                biodata.alamat, 
                biodata.nomor_hp,
                biodata.id_user
            )
        )
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return biodata
    
    def update(self, biodata: Biodata) -> Biodata:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("UPDATE biodata SET nama_lengkap=?, nomor_induk=?, alamat=?, nomor_hp=?, id_user=? WHERE id=?", (biodata.nama_lengkap, biodata.nomor_induk, biodata.alamat, biodata.nomor_hp, biodata.id_user, biodata.id))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        return biodata
    
    def delete_by_id(self, id: str) -> None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("DELETE FROM biodata WHERE id=?", (id,))
        koneksi.commit()
        cursor.close()
        koneksi.close()

    def delete_by_id_user(self, id_user: str) -> None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("DELETE FROM biodata WHERE id_user=?", (id_user,))
        koneksi.commit()
        cursor.close()
        koneksi.close()
        
    def get_all(self) -> list[Biodata]:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute("SELECT * FROM biodata")
        rows = cursor.fetchall()
        cursor.close()
        koneksi.close()
        
        return [biodata_from_dict(row) for row in rows]
    
    def get_by_id(self, id: str) -> Biodata | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            "SELECT * FROM biodata WHERE id=?", 
            (id,)
            )
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else biodata_from_dict(row)
    
    def get_by_id_user(self, id_user: str) -> Biodata | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        cursor.execute(
            "SELECT * FROM biodata WHERE id_user=?", 
            (id_user,)
            )
        row = cursor.fetchone()
        cursor.close()
        koneksi.close()
        
        return None if row is None else biodata_from_dict(row)
    
    def get_by_id_users(self, id_user: str) -> Biodata | None:
        koneksi = get_connection_users()
        cursor = koneksi.cursor()
        if not isinstance(id_user, tuple):
            id_user = tuple(id_user)
        
        query = "SELECT * FROM biodata WHERE id_user IN ({})".format(','.join('?' for _ in id_user))
        cursor.execute(query, id_user)
        result = cursor.fetchall()
        # Convert result ke objek dosen yang sesuai, misalnya:
        return [Biodata(id=row[0], nama_lengkap=row[1], nomor_induk=row[2], alamat=row[3], nomor_hp=row[4], id_user=row[5]) for row in result]