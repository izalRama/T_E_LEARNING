PRAGMA foreign_keys = ON;

-- Tabel: matakuliah
CREATE TABLE nilai_akhir (
    id TEXT PRIMARY KEY,
    kehadiran INTEGER,
    rata_tugas INTEGER,
    uts INTEGER,
    uas INTEGER,
    nilai_akhir FLOAT,
    grade TEXT,
    id_matakuliah TEXT,
    id_mahasiswa TEXT
);

CREATE TABLE bobot_penilaian (
    id TEXT PRIMARY KEY,
    bobot_kehadiran INTEGER,
    bobot_tugas INTEGER,
    bobot_uts INTEGER,
    bobot_uas INTEGER,
    id_kelas TEXT
);
