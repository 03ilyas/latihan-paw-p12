from typing import Optional
from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from .database import get_db
from .models import Matkul

app = FastAPI(title="API KRS PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=4, max_length=20, pattern=r"^[A-Z0-9-]+$")
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)
    deskripsi: Optional[str] = Field(default=None, max_length=500)


class MatkulUpdate(BaseModel):
    nama: str = Field(..., min_length=3, max_length=100)
    sks: int = Field(..., ge=1, le=6)
    deskripsi: Optional[str] = Field(default=None, max_length=500)


class MatkulOut(MatkulIn):
    id: int

    model_config = {"from_attributes": True}


@app.get("/")
def beranda():
    return {"pesan": "API KRS PostgreSQL aktif"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: Optional[int] = Query(None, ge=1, le=6),
    limit: int = Query(11, ge=1, le=50),
    db: Session = Depends(get_db),
):
    query = db.query(Matkul)
    if sks is not None:
        query = query.filter(Matkul.sks == sks)
    return query.order_by(Matkul.id).limit(limit).all()


@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def tambah_matkul(data: MatkulIn, db: Session = Depends(get_db)):
    duplikat = db.query(Matkul).filter(Matkul.kode.ilike(data.kode)).first()
    if duplikat:
        raise HTTPException(
            status_code=409,
            detail=f"Kode mata kuliah {data.kode} sudah terdaftar di basis data",
        )
    matkul_baru = Matkul(**data.model_dump())
    db.add(matkul_baru)
    db.commit()
    db.refresh(matkul_baru)
    return matkul_baru


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulUpdate, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode.ilike(kode)).first()
    if not matkul:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    matkul.nama = data.nama
    matkul.sks = data.sks
    matkul.deskripsi = data.deskripsi
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode.ilike(kode)).first()
    if not matkul:
        raise HTTPException(status_code=404, detail=f"Mata kuliah {kode} tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return
