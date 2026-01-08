# CAPA DE LÓGICA DE NEGOCIO - Servicio de Pedidos
# Toda la lógica de negocio relacionada con pedidos está aquí

from sqlalchemy.orm import Session
from models.pedido import Pedido
from services.producto_service import obtener_productos_por_ids

def crear_pedido(db: Session, cliente: str, tipo_cliente: str,
                 productos_ids: list, forma_pago: str) -> Pedido:
    """Crea un nuevo pedido y calcula el monto total"""
    # Obtener productos para calcular monto
    productos = obtener_productos_por_ids(db, productos_ids)
    monto_total = sum(p.precio for p in productos)

    # Convertir lista de IDs a string separado por comas
    ids_str = ",".join(map(str, productos_ids))

    pedido = Pedido(
        cliente=cliente,
        tipo_cliente=tipo_cliente,
        productos_ids=ids_str,
        estado="pendiente",
        forma_pago=forma_pago,
        monto_total=monto_total
    )
    db.add(pedido)
    db.commit()
    db.refresh(pedido)
    return pedido

def listar_pedidos(db: Session) -> list:
    """Lista todos los pedidos"""
    return db.query(Pedido).all()

def actualizar_estado_pedido(db: Session, pedido_id: int, estado: str) -> Pedido:
    """Actualiza el estado de un pedido"""
    pedido = db.query(Pedido).filter(Pedido.id == pedido_id).first()
    if pedido:
        pedido.estado = estado
        db.commit()
        db.refresh(pedido)
    return pedido
