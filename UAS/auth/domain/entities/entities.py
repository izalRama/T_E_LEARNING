from dataclasses import dataclass

@dataclass
class User:
    id: str
    username: str
    password: str
    peran: str 

@dataclass
class UserAccount:
    id: str
    username: str
    password: str
    role: str 
    status: str

@dataclass
class UsernameUserAccount:
    id: str
    username: str

@dataclass
class PasswordUserAccount:
    id: str
    password: str

@dataclass
class StatusUserAccount:
    id: str
    status: str

@dataclass
class Biodata:
    id: str
    nama_lengkap: str
    nomor_induk: str
    alamat: str 
    nomor_hp: str
    id_user: str

