# CAPA DE PRESENTACIÓN (API) - Router de Productos
# Solo expone endpoints, delega lógica a services

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from services import producto_service

router = APIRouter(prefix="/api/productos", tags=["productos"])

# Esquema para recibir datos
class ProductoCreate(BaseModel):
    tipo: str
    diseno: str
    materiales: str
    precio: float
    stock: int
    artesana: str
    destacado: bool = False

@router.post("")
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    """Endpoint para crear producto - delega a service"""
    return producto_service.crear_producto(
        db, producto.tipo, producto.diseno, producto.materiales,
        producto.precio, producto.stock, producto.artesana, producto.destacado
    )

@router.get("")
def listar_productos(db: Session = Depends(get_db)):
    """Endpoint para listar productos - delega a service"""
    return producto_service.listar_productos(db)

@router.get("/destacados")
def listar_productos_destacados(db: Session = Depends(get_db)):
    """Endpoint para listar productos destacados - delega a service"""
    return producto_service.listar_productos_destacados(db)
