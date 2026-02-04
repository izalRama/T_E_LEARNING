CREATE TABLE tugas (
    id TEXT PRIMARY KEY,
    nama_tugas TEXT NOT NULL,
    deskripsi TEXT,
    batas_waktu DATETIME NOT NULL,
    id_kelas TEXT NOT NULL
);

CREATE TABLE penyerahan_tugas (
    id TEXT PRIMARY KEY,
    dokumen TEXT,
    waktu_penyerahan DATETIME,
    id_tugas TEXT NOT NULL,
    id_mahasiswa TEXT NOT NULL
);

CREATE TABLE penilaian (
    id TEXT PRIMARY KEY,
    nilai INTEGER NOT NULL,
    id_penyerahan TEXT NOT NULL
);
