from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from .database import Base


class Mahasiswa(Base):
    __tablename__ = "mahasiswa"

    id = Column(Integer, primary_key=True, index=True)
    nim = Column(String(20), unique=True, nullable=False)
    nama = Column(String(100), nullable=False)
    aktif = Column(Boolean, nullable=False, server_default="true")

    krs_list = relationship("Krs", back_populates="mahasiswa", cascade="all, delete-orphan")


class Matkul(Base):
    __tablename__ = "matkul"

    id = Column(Integer, primary_key=True, index=True)
    kode = Column(String(20), unique=True, nullable=False)
    nama = Column(String(100), nullable=False)
    sks = Column(Integer, nullable=False)

    krs_list = relationship("Krs", back_populates="matkul", cascade="all, delete-orphan")


class Krs(Base):
    __tablename__ = "krs"

    mahasiswa_id = Column(Integer, ForeignKey("mahasiswa.id", ondelete="CASCADE"), primary_key=True)
    matkul_id = Column(Integer, ForeignKey("matkul.id", ondelete="CASCADE"), primary_key=True)
    semester = Column(Integer, primary_key=True, nullable=False)

    mahasiswa = relationship("Mahasiswa", back_populates="krs_list")
    matkul = relationship("Matkul", back_populates="krs_list")