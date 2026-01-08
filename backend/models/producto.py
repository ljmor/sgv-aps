# CAPA DE DATOS - Modelo Producto
# Solo representa la entidad, sin lógica de negocio

from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base

class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String, nullable=False)          # collar, arete, manilla, etc.
    diseno = Column(String, nullable=False)        # diseño del producto
    materiales = Column(String, nullable=False)    # materiales utilizados
    precio = Column(Float, nullable=False)         # precio de venta
    stock = Column(Integer, nullable=False)        # cantidad disponible
    artesana = Column(String, nullable=False)      # artesana responsable
    destacado = Column(Boolean, default=False)     # producto destacado para promoción
