# SGV-APS - Sistema de Gestión y Venta de Artesanías del Pueblo Saraguro
# Punto de entrada de la aplicación FastAPI

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import engine, Base
from routers import productos, pedidos, eventos

# Importar modelos para crear tablas
from models.producto import Producto
from models.pedido import Pedido
from models.evento import Evento

# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Crear aplicación FastAPI
app = FastAPI(
    title="SGV-APS",
    description="Sistema de Gestión y Venta de Artesanías del Pueblo Saraguro"
)

# Configurar CORS para permitir peticiones del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(productos.router)
app.include_router(pedidos.router)
app.include_router(eventos.router)

@app.get("/")
def root():
    return {"mensaje": "SGV-APS - API funcionando"}
