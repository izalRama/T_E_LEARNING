from auth.domain.entities.entities import (Biodata, PasswordUserAccount, StatusUserAccount, User,
    UserAccount, UsernameUserAccount)
from auth.domain.services import IdGeneratorService, PasswordService
from auth.domain.repositories.repositories import (
    UserRepository,
    UserAccountRepository,
    BiodataRepository
    
)
from auth.application.result import Result

# Authentication
class RegisterUserAccountUseCase:
    def __init__(
        self,
        user_account_repository: UserAccountRepository,
        id_generator_service: IdGeneratorService,
        password_service: PasswordService,
    ):
        self.user_account_repository = user_account_repository
        self.id_generator_service = id_generator_service
        self.password_service = password_service

    def execute(self, username: str, password: str, role: str) -> Result:
        id = self.id_generator_service.generate_id()
        password = self.password_service.hash_password(password)
        status = "inactive"
        user = UserAccount(id=id, username=username, password=password, role=role, status=status)
        hasil = self.user_account_repository.add(user)
        return Result.ok()
    
class LoginUserAccountUseCase:
    def __init__(self, user_account_repository: UserAccountRepository, password_service: PasswordService):
        self.user_account_repository = user_account_repository
        self.password_service = password_service

    def execute(self, username: str, password: str) -> Result:
        user = self.user_account_repository.get_by_username(username)
        if user is None:
            return Result.error("User tidak ditemukan")
        if not self.password_service.check_password(password, user.password):
            return Result.error("Password salah")

        # Jika login berhasil, kembalikan user dalam hasil OK
        return Result.ok({
            "user_id": user.id,
            "username": user.username,
            "role": user.role,  
            "status": user.status  # Tambahkan informasi lain yang diperlukan
        })
    
class LogoutUserAccountUseCase:
    def __init__(self, user_account_repository: UserAccountRepository):
        self.user_account_repository = user_account_repository
        
    def execute(self, username: str) -> Result:
        user = self.user_account_repository.get_by_username(username)
        if user is None:
            return Result.error("User tidak ditemukan")
        return Result.ok(user)

class CheckUserAccountUseCase:
    def __init__(self, user_account_repository: UserAccountRepository):
        self.user_account_repository = user_account_repository
        
    def execute(self, id: str) -> Result:
        user = self.user_account_repository.get_by_id(id)
        if user is None:
            return Result.error("User tidak ditemukan")
        return Result.ok(user)

# class TambahUserAccountUseCase:
#     def __init__(self, user_account_repo, biodata_repo, id_gen: IdGeneratorService):
#         self.user_account_repo = user_account_repo
#         self.biodata_repo = biodata_repo
#         self.id_gen = id_gen

#     def execute(
#             self, 
#             username: str, 
#             password: str, 
#             role: str, 
#             nama_lengkap: str,
#             nomor_induk: str,
#             status: str,
#             nomor_hp: str,
#             ) -> Result:
#         id = self.id_gen.generate_id()
#         user_account = UserAccount(
#             id=id, 
#             username=username, 
#             password=password, 
#             role=role, 
#             status="active"
#             )
#         self.user_account_repo.add(user_account)
#         biodata = Biodata(
#             id=id, 
#             nama_lengkap=nama_lengkap, 
#             nomor_induk=nomor_induk, 
#             status=status, 
#             nomor_hp=nomor_hp,
#             id_user=id
#             )
#         self.biodata_repo.add(user_account)
#         return Result.ok()
    
class TambahUserAccountUseCase:
    def __init__(
            self, 
            repo: UserAccountRepository, 
            id_gen: IdGeneratorService, 
            password_service: PasswordService,
            ):
        self.repo = repo
        self.id_gen = id_gen
        self.password_service = password_service

    def execute(
            self, 
            username: str, 
            password: str, 
            role: str,
            status: str
            ) -> Result:
        
        print("USECASE DIPANGGIL 🔥")
        print("PASSWORD MASUK:", password)   

        id = self.id_gen.generate_id()
        password_hash = self.password_service.hash_password(password)
        
        print("PASSWORD HASH:", password_hash)

        user_account = UserAccount(
            id=id, 
            username=username, 
            password=password_hash, 
            role=role, 
            status=status
            )
        self.repo.add(user_account)
        return Result.ok(id)
    
class TambahBiodataUseCase:
    def __init__(self, repo: BiodataRepository, id_gen: IdGeneratorService):
        self.repo = repo
        self.id_gen = id_gen

    def execute(
            self, 
            nama_lengkap: str,
            nomor_induk: str,
            nomor_hp: str,
            alamat: str,
            id_user: str,
            ) -> Result:
        id = self.id_gen.generate_id()
        biodata = Biodata(
            id=id, 
            nama_lengkap=nama_lengkap, 
            nomor_induk=nomor_induk, 
            nomor_hp=nomor_hp,
            alamat=alamat,
            id_user=id_user
            )
        self.repo.add(biodata)
        return Result.ok()

class UpdateUserAccountUseCase:
    def __init__(
            self, 
            repo: UserAccountRepository,
            password_service: PasswordService,
            ):
        self.repo = repo
        self.password_service = password_service

    def execute(
            self, 
            id: str, 
            username: str, 
            password: str, 
            role: str, 
            status: str) -> Result:
        password_hash = self.password_service.hash_password(password)
        user_account = UserAccount(
            id=id, 
            username=username, 
            password=password_hash, 
            role=role, 
            status=status
            )
        self.repo.update(user_account)
        return Result.ok()
    
class UpdateUsernameUserAccountUseCase:
    def __init__(
            self, 
            repo: UserAccountRepository,
            ):
        self.repo = repo

    def execute(
            self, 
            id: str, 
            username: str
            ) -> Result:
        user_account = UsernameUserAccount(
            id=id, 
            username=username
            )
        self.repo.update_username(user_account)
        return Result.ok()
    
class UpdatePasswordUserAccountUseCase:
    def __init__(
            self, 
            repo: UserAccountRepository,
            password_service: PasswordService,
            ):
        self.repo = repo
        self.password_service = password_service

    def execute(
            self, 
            id: str,  
            password: str
            ) -> Result:
        password_hash = self.password_service.hash_password(password)
        user_account = PasswordUserAccount(
            id=id,  
            password=password_hash
            )
        self.repo.update_password(user_account)
        return Result.ok()
    
class UpdateStatusUserAccountUseCase:
    def __init__(
            self, 
            repo: UserAccountRepository,
            ):
        self.repo = repo

    def execute(
            self, 
            id: str, 
            status: str
            ) -> Result:
        user_account = StatusUserAccount(
            id=id, 
            status=status
            )
        self.repo.update_status(user_account)
        return Result.ok()
    
class UpdateBiodataUseCase:
    def __init__(self, repo: BiodataRepository):
        self.repo = repo

    def execute(
            self, 
            id: str, 
            nama_lengkap: str, 
            nomor_induk: str, 
            alamat: str, 
            nomor_hp: str, 
            id_user: str) -> Result:
        biodata = Biodata(
            id=id, 
            nama_lengkap=nama_lengkap, 
            nomor_induk=nomor_induk, 
            alamat=alamat, 
            nomor_hp=nomor_hp, 
            id_user=id_user
            )
        self.repo.update(biodata)
        return Result.ok()

class DeleteUserAccountUseCase:
    def __init__(self, repo: UserAccountRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()

class DeleteBiodataUseCase:
    def __init__(self, repo: BiodataRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        self.repo.delete_by_id(id)
        return Result.ok()

class DaftarMahasiswaUserAccountUseCase:
    def __init__(self, ua_repo, b_repo):
        self.ua_repo = ua_repo
        self.b_repo = b_repo

    def execute(self) -> Result:
        mhs = self.ua_repo.get_mahasiswa()
        bio = self.b_repo.get_all()

        bio_map = {n.id_user: n for n in bio}

        hasil = []
        for data in mhs:
            bio = bio_map.get(data.id)

            hasil.append({
                "id_user": data.id,
                "nama_lengkap": bio.nama_lengkap if bio else None,
                "nomor_induk": bio.nomor_induk if bio else None,
                "alamat": bio.alamat if bio else None,
                "nomor_hp": bio.nomor_hp if bio else None,
            })
            
        return Result.ok(hasil)

class DaftarDosenUserAccountUseCase:
    def __init__(self, ua_repo, b_repo):
        self.ua_repo = ua_repo
        self.b_repo = b_repo

    def execute(self) -> Result:
        dosen = self.ua_repo.get_dosen()
        bio = self.b_repo.get_all()

        bio_map = {n.id_user: n for n in bio}

        hasil = []
        for data in dosen:
            bio = bio_map.get(data.id)

            hasil.append({
                "id_user": data.id,
                "nama_lengkap": bio.nama_lengkap if bio else None,
                "nomor_induk": bio.nomor_induk if bio else None,
                "alamat": bio.alamat if bio else None,
                "nomor_hp": bio.nomor_hp if bio else None,
            })
            
        return Result.ok(hasil)
    
class DaftarRegistrasiUserAccountUseCase:
    def __init__(self, ua_repo, b_repo):
        self.ua_repo = ua_repo
        self.b_repo = b_repo

    def execute(self) -> Result:
        mhs = self.ua_repo.get_registered()
        bio = self.b_repo.get_all()

        bio_map = {n.id_user: n for n in bio}

        hasil = []
        for data in mhs:
            bio = bio_map.get(data.id)

            hasil.append({
                "id_user": data.id,
                "role": data.role,
                "nama_lengkap": bio.nama_lengkap if bio else None,
                "nomor_induk": bio.nomor_induk if bio else None,
                "alamat": bio.alamat if bio else None,
                "nomor_hp": bio.nomor_hp if bio else None,
            })
            
        return Result.ok(hasil)

class DetailDataUseCase:
    def __init__(self, ua_repo, b_repo):
        self.ua_repo = ua_repo
        self.b_repo = b_repo

    def execute(self, id: str) -> Result:
        # Ambil user account berdasarkan ID
        ua = self.ua_repo.get_by_id(id)
        
        # Ambil biodata berdasarkan id_user
        bio = self.b_repo.get_by_id_user(id)
        
        # Pastikan bio adalah objek tunggal, bukan list
        if not bio:
            return Result.error("Biodata tidak ditemukan")
        
        # Hasil gabungan data user account dan biodata
        hasil = {
            "username": ua.username,
            "password": ua.password,
            "role": ua.role,
            "status": ua.status,
            "id_user": ua.id,
            "nama_lengkap": bio.nama_lengkap,
            "nomor_induk": bio.nomor_induk,
            "alamat": bio.alamat,
            "nomor_hp": bio.nomor_hp,
        }
        
        # Kembalikan hasil sebagai objek sukses
        return Result.ok(hasil)

    
class DetailBiodataByUserIdUseCase:
    def __init__(self, repo: BiodataRepository):
        self.repo = repo

    def execute(self, id: str) -> Result:
        mhs = self.repo.get_by_id_user(id)
        if mhs is None:
            return Result.error("Biodata tidak ditemukan")
        return Result.ok(mhs)