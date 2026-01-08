# CAPA DE LÓGICA DE NEGOCIO - Servicio de Eventos
# Toda la lógica de negocio relacionada con eventos está aquí

from sqlalchemy.orm import Session
from models.evento import Evento

def crear_evento(db: Session, nombre: str, fecha: str, descripcion: str) -> Evento:
    """Registra una nueva feria o evento"""
    evento = Evento(
        nombre=nombre,
        fecha=fecha,
        descripcion=descripcion
    )
    db.add(evento)
    db.commit()
    db.refresh(evento)
    return evento

def listar_eventos(db: Session) -> list:
    """Lista todos los eventos"""
    return db.query(Evento).all()
