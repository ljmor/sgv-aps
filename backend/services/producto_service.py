# CAPA DE LÓGICA DE NEGOCIO - Servicio de Productos
# Toda la lógica de negocio relacionada con productos está aquí

from sqlalchemy.orm import Session
from models.producto import Producto

def crear_producto(db: Session, tipo: str, diseno: str, materiales: str,
                   precio: float, stock: int, artesana: str, destacado: bool = False) -> Producto:
    """Crea un nuevo producto artesanal"""
    producto = Producto(
        tipo=tipo,
        diseno=diseno,
        materiales=materiales,
        precio=precio,
        stock=stock,
        artesana=artesana,
        destacado=destacado
    )
    db.add(producto)
    db.commit()
    db.refresh(producto)
    return producto

def listar_productos(db: Session) -> list:
    """Lista todos los productos"""
    return db.query(Producto).all()

def listar_productos_destacados(db: Session) -> list:
    """Lista productos destacados para promoción"""
    return db.query(Producto).filter(Producto.destacado == True).all()

def obtener_producto(db: Session, producto_id: int) -> Producto:
    """Obtiene un producto por ID"""
    return db.query(Producto).filter(Producto.id == producto_id).first()

def obtener_productos_por_ids(db: Session, ids: list) -> list:
    """Obtiene múltiples productos por sus IDs"""
    return db.query(Producto).filter(Producto.id.in_(ids)).all()
