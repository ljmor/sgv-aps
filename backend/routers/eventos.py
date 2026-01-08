# CAPA DE PRESENTACIÓN (API) - Router de Eventos
# Solo expone endpoints, delega lógica a services

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from services import evento_service

router = APIRouter(prefix="/api/eventos", tags=["eventos"])

# Esquema para recibir datos
class EventoCreate(BaseModel):
    nombre: str
    fecha: str
    descripcion: str

@router.post("")
def crear_evento(evento: EventoCreate, db: Session = Depends(get_db)):
    """Endpoint para crear evento - delega a service"""
    return evento_service.crear_evento(db, evento.nombre, evento.fecha, evento.descripcion)

@router.get("")
def listar_eventos(db: Session = Depends(get_db)):
    """Endpoint para listar eventos - delega a service"""
    return evento_service.listar_eventos(db)
