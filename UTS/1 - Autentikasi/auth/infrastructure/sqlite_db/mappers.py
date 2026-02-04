from auth.domain.entities.entities import User, UserAccount, Biodata

def user_to_dict(user: User) -> dict:
    return {
        "id": user.id,
        "username": user.username,
        "password": user.password,
        "status": user.status,
    }
    
def user_from_dict(user_dict: dict) -> User:
    return User(
        id=user_dict["id"],
        username=user_dict["username"],
        password=user_dict["password"],
        status=user_dict["status"],
    )

def user_account_to_dict(user_account: UserAccount) -> dict:
    return {
        "id": user_account.id,
        "username": user_account.username,
        "password": user_account.password,
        "role": user_account.role,
        "status": user_account.status,
    }
    
def user_account_from_dict(user_account_dict: dict) -> UserAccount:
    return UserAccount(
        id=user_account_dict["id"],
        username=user_account_dict["username"],
        password=user_account_dict["password"],
        role=user_account_dict["role"],
        status=user_account_dict["status"],
    )

def biodata_to_dict(biodata: Biodata) -> dict:
    return {
        "id": biodata.id,
        "nama_lengkap": biodata.nama_lengkap,
        "nomor_induk": biodata.nomor_induk,
        "alamat": biodata.alamat,
        "nomor_hp": biodata.nomor_hp,
        "id_user": biodata.id_user,
    }
    
def biodata_from_dict(biodata_dict: dict) -> Biodata:
    return Biodata(
        id=biodata_dict["id"],
        nama_lengkap=biodata_dict["nama_lengkap"],
        nomor_induk=biodata_dict["nomor_induk"],
        alamat=biodata_dict["alamat"],
        nomor_hp=biodata_dict["nomor_hp"],
        id_user=biodata_dict["id_user"],
    )

