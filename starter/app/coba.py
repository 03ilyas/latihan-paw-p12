from starter.app.database import SessionLocal
from starter.app.models import Krs, Mahasiswa, Matkul

db = SessionLocal()
try:
    print("=== DAFTAR MAHASISWA ===")
    for m in db.query(Mahasiswa).all():
        print(f"{m.id}. {m.nim} - {m.nama}")

    print("\n=== DAFTAR MATA KULIAH ===")
    for mk in db.query(Matkul).all():
        print(f"{mk.id}. [{mk.kode}] {mk.nama} ({mk.sks} SKS)")

    print("\n=== DAFTAR KRS (JOIN VIA ORM) ===")
    for item in db.query(Krs).all():
        print(
            f"Semester {item.semester} | {item.mahasiswa.nim} ({item.mahasiswa.nama}) "
            f"-> {item.matkul.kode} - {item.matkul.nama} ({item.matkul.sks} SKS)"
        )
finally:
    db.close()