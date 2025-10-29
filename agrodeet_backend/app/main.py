# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth

app = FastAPI()

app.include_router(auth.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Cambia esto si tienes dominio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
