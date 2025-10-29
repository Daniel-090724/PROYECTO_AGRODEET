# schemas/usuario.py
from pydantic import BaseModel, EmailStr

class UsuarioCreate(BaseModel):
    nombre: str
    email: EmailStr
    contraseña: str

class UsuarioLogin(BaseModel):
    email: EmailStr
    contraseña: str

class UsuarioRead(BaseModel):
    idUsuario: int
    nombre: str
    email: EmailStr
    estado: str

    class Config:
        orm_mode = True
