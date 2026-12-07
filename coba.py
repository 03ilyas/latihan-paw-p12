from starter.app.database import SessionLocal
from starter.app.models import Matkul

db = SessionLocal()
try:
    # Tambah satu mata kuliah baru jika belum ada (uji persistensi data)
    kode_baru = "IF25-305"
    cek = db.query(Matkul).filter(Matkul.kode == kode_baru).first()
    if not cek:
        mk_baru = Matkul(kode=kode_baru, nama="Pemrograman Aplikasi Web", sks=3)
        db.add(mk_baru)
        db.commit()
        print(f"[INFO] Mata kuliah {kode_baru} berhasil ditambahkan dan di-commit.")
    else:
        print(f"[INFO] Mata kuliah {kode_baru} sudah ada di basis data PostgreSQL.")

    # Cetak daftar mata kuliah ber-SKS 3 diurutkan berdasarkan nama (ASC)
    print("\n=== MATA KULIAH BER-SKS 3 (URUT NAMA) ===")
    daftar_sks3 = (
        db.query(Matkul)
        .filter(Matkul.sks == 3)
        .order_by(Matkul.nama.asc())
        .all()
    )
    for idx, mk in enumerate(daftar_sks3, start=1):
        print(f"{idx}. [{mk.kode}] {mk.nama} ({mk.sks} SKS)")
finally:
    db.close()
