# CAPA DE PRESENTACIÓN (API) - Router de Pedidos
# Solo expone endpoints, delega lógica a services

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from database import get_db
from services import pedido_service

router = APIRouter(prefix="/api/pedidos", tags=["pedidos"])

# Esquema para recibir datos
class PedidoCreate(BaseModel):
    cliente: str
    tipo_cliente: str          # local / turista
    productos_ids: List[int]
    forma_pago: str            # efectivo / transferencia / tarjeta

@router.post("")
def crear_pedido(pedido: PedidoCreate, db: Session = Depends(get_db)):
    """Endpoint para crear pedido - delega a service"""
    return pedido_service.crear_pedido(
        db, pedido.cliente, pedido.tipo_cliente,
        pedido.productos_ids, pedido.forma_pago
    )

@router.get("")
def listar_pedidos(db: Session = Depends(get_db)):
    """Endpoint para listar pedidos - delega a service"""
    return pedido_service.listar_pedidos(db)
