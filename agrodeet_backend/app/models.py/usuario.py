# models/usuario.py
from sqlalchemy import Column, Integer, String, ForeignKey
from app.db.base import Base

class Usuario(Base):
    __tablename__ = "usuario"

    idUsuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    email = Column(String(100), unique=True, index=True)
    contraseñaHash = Column(String(255))
    idRol = Column(Integer, ForeignKey("rol.idRol"))
    estado = Column(String(20))
