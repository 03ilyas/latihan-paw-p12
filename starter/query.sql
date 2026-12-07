-- 1. Tambah data mahasiswa sendiri (NIM 123140016 - Ilyas Ramadhan)
INSERT INTO mahasiswa (nim, nama)
VALUES ('123140016', 'Ilyas Ramadhan');

-- Daftarkan KRS semester 3 untuk mahasiswa baru (ID = 4) ke matkul ID 1 dan 2
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES (4, 1, 3), (4, 2, 3);

-- 2. Query JOIN menampilkan daftar mata kuliah yang diambil setiap mahasiswa beserta total SKS
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    STRING_AGG(mk.nama, ', ') AS daftar_matkul,
    SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k ON m.id = k.mahasiswa_id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
ORDER BY m.nim;

-- 3. Transaksi yang menambah baris lalu dibatalkan dengan ROLLBACK
BEGIN;
INSERT INTO matkul (kode, nama, sks)
VALUES ('IF25-99999', 'Mata Kuliah Simulasi Rollback', 3);
SELECT * FROM matkul WHERE kode = 'IF25-99999';
ROLLBACK;

-- Verifikasi bahwa data simulasi tidak tersimpan setelah ROLLBACK
SELECT * FROM matkul WHERE kode = 'IF25-99999';