# CAPA DE DATOS - Modelo Evento
# Solo representa la entidad, sin lógica de negocio

from sqlalchemy import Column, Integer, String
from database import Base

class Evento(Base):
    __tablename__ = "eventos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)        # nombre del evento/feria
    fecha = Column(String, nullable=False)         # fecha del evento
    descripcion = Column(String, nullable=False)   # descripción del evento
