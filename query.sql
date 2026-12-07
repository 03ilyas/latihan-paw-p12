-- 1. Basis data krs_123140016 dibuat lalu diisi dengan schema.sql dan seed.sql

-- 2. Tambahkan data mahasiswa sendiri dan ambil tiga mata kuliah semester 3 ke tabel krs
INSERT INTO mahasiswa (nim, nama)
VALUES ('123140016', 'Ilyas Ramadhan');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES (4, 1, 3), (4, 2, 3), (4, 3, 3);

-- 3. Query KRS lengkap semester 3 dengan JOIN tiga tabel (mahasiswa, krs, matkul)
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode AS kode_matkul,
    mk.nama AS nama_matkul,
    mk.sks,
    k.semester
FROM krs k
JOIN mahasiswa m ON k.mahasiswa_id = m.id
JOIN matkul mk ON k.matkul_id = mk.id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- 4. Query total SKS per mahasiswa yang di atas 6, dengan GROUP BY dan HAVING
SELECT 
    m.nim,
    m.nama AS nama_mahasiswa,
    SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k ON m.id = k.mahasiswa_id
JOIN matkul mk ON k.matkul_id = mk.id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;
