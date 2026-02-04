-- sqlite3

CREATE TABLE users (
    id TEXT PRIMARY KEY,
    username TEXT,
    password TEXT,
    peran TEXT
);

CREATE TABLE user_account (
    id TEXT PRIMARY KEY,
    username TEXT,
    password TEXT,
    role TEXT,
    status TEXT
);

CREATE TABLE biodata (
    id TEXT PRIMARY KEY,
    nama_lengkap TEXT,
    nomor_induk TEXT,
    alamat TEXT,
    nomor_hp TEXT,
    id_user TEXT
);