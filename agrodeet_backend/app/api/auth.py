# api/auth.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.usuario import Usuario
from schemas.usuario import UsuarioCreate, UsuarioLogin, UsuarioRead
from core.security import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register", response_model=UsuarioRead)
def register(user: UsuarioCreate, db: Session = Depends(get_db)):
    if db.query(Usuario).filter_by(email=user.email).first():
        raise HTTPException(status_code=400, detail="Email ya registrado")
    nuevo_usuario = Usuario(
        nombre=user.nombre,
        email=user.email,
        contraseñaHash=hash_password(user.contraseña),
        estado="activo"
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

@router.post("/login")
def login(user: UsuarioLogin, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter_by(email=user.email).first()
    if not usuario or not verify_password(user.contraseña, usuario.contraseñaHash):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    token = create_access_token({"sub": usuario.email})
    return {"access_token": token, "token_type": "bearer"}
