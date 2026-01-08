# CAPA DE DATOS - Modelo Pedido
# Solo representa la entidad, sin lógica de negocio

from sqlalchemy import Column, Integer, String, Float
from database import Base

class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, index=True)
    cliente = Column(String, nullable=False)           # nombre del cliente
    tipo_cliente = Column(String, nullable=False)      # local / turista
    productos_ids = Column(String, nullable=False)     # IDs de productos (separados por coma)
    estado = Column(String, default="pendiente")       # pendiente / enviado / entregado
    forma_pago = Column(String, nullable=False)        # efectivo / transferencia / tarjeta
    monto_total = Column(Float, nullable=False)        # monto total del pedido
