# SGV-APS - Sistema de Gestión y Venta de Artesanías del Pueblo Saraguro

Sistema web para la gestión de productos artesanales, pedidos y eventos del Pueblo Saraguro.

## Descripción del Sistema

El SGV-APS permite:
- **Gestión de Productos**: Registrar y listar artesanías (collares, aretes, manillas, etc.)
- **Gestión de Pedidos**: Crear pedidos de clientes con cálculo automático del monto total
- **Gestión de Eventos**: Registrar ferias y eventos de promoción

## Arquitectura de 3 Capas

El sistema implementa una arquitectura cliente/servidor de **3 capas con separación lógica estricta**:

```
┌─────────────────────────────────────────────────────────────────┐
│                    CAPA DE PRESENTACIÓN                         │
│                         (Cliente)                               │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Frontend (HTML + CSS + JavaScript)                      │  │
│  │  - index.html, pedidos.html, eventos.html               │  │
│  │  - app.js (Fetch API para consumir REST)                │  │
│  │  - Solo consume la API, NO accede a datos directamente  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│                              │ HTTP/REST (fetch)                │
│                              ▼                                  │
├─────────────────────────────────────────────────────────────────┤
│                    CAPA DE LÓGICA DE NEGOCIO                    │
│                         (Servidor)                              │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Routers (FastAPI)                                       │  │
│  │  - productos.py, pedidos.py, eventos.py                 │  │
│  │  - Exponen endpoints REST, delegan a services           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│                              ▼                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Services                                                │  │
│  │  - producto_service.py, pedido_service.py               │  │
│  │  - evento_service.py                                    │  │
│  │  - Contienen TODA la lógica de negocio                  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│                              │ SQLAlchemy ORM                   │
│                              ▼                                  │
├─────────────────────────────────────────────────────────────────┤
│                       CAPA DE DATOS                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Models (SQLAlchemy)                                     │  │
│  │  - producto.py, pedido.py, evento.py                    │  │
│  │  - Solo representan entidades                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│                              ▼                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  SQLite (sgv_aps.db)                                     │  │
│  │  - Solo accedida por la capa de lógica de negocio       │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

### Principios de la Arquitectura

1. **El cliente SOLO consume la API** mediante `fetch()`
2. **Los routers NO contienen lógica de negocio**, solo delegan a services
3. **La lógica de negocio está en services**, que acceden a datos via ORM
4. **Los modelos SOLO representan entidades**, sin lógica
5. **La base de datos SOLO es accedida por la capa de lógica de negocio**

## Estructura del Proyecto

```
SGV-APS/
│
├── frontend/
│   ├── index.html          # Página de productos
│   ├── pedidos.html        # Página de pedidos
│   ├── eventos.html        # Página de eventos
│   ├── style.css           # Estilos CSS
│   └── app.js              # JavaScript (Fetch API)
│
├── backend/
│   ├── main.py             # Punto de entrada FastAPI
│   ├── database.py         # Configuración SQLAlchemy
│   ├── models/
│   │   ├── producto.py     # Modelo Producto
│   │   ├── pedido.py       # Modelo Pedido
│   │   └── evento.py       # Modelo Evento
│   ├── services/
│   │   ├── producto_service.py   # Lógica de productos
│   │   ├── pedido_service.py     # Lógica de pedidos
│   │   └── evento_service.py     # Lógica de eventos
│   └── routers/
│       ├── productos.py    # Endpoints de productos
│       ├── pedidos.py      # Endpoints de pedidos
│       └── eventos.py      # Endpoints de eventos
│
├── README.md
└── sgv_aps.db              # Base de datos SQLite (se crea automáticamente)
```

## Cómo Ejecutar

### 1. Instalar dependencias

```bash
pip install fastapi uvicorn sqlalchemy
```

### 2. Ejecutar el Backend

```bash
cd backend
uvicorn main:app --reload
```

El servidor estará disponible en: `http://localhost:8000`

API Docs (Swagger): `http://localhost:8000/docs`

### 3. Abrir el Frontend

Abrir directamente en el navegador:
- `frontend/index.html` - Gestión de Productos
- `frontend/pedidos.html` - Gestión de Pedidos
- `frontend/eventos.html` - Gestión de Eventos

**Nota**: El frontend debe abrirse como archivo local o servirse con un servidor HTTP simple:

```bash
cd frontend
python -m http.server 5500
```

Luego acceder a: `http://localhost:5500`

## Endpoints de la API

### Productos
- `GET /api/productos` - Listar productos
- `POST /api/productos` - Crear producto

### Pedidos
- `GET /api/pedidos` - Listar pedidos
- `POST /api/pedidos` - Crear pedido

### Eventos
- `GET /api/eventos` - Listar eventos
- `POST /api/eventos` - Crear evento

## Stack Tecnológico

| Capa | Tecnología |
|------|------------|
| Presentación (Cliente) | HTML5, CSS3, JavaScript Vanilla |
| Lógica de Negocio (Servidor) | Python 3, FastAPI |
| Datos | SQLite, SQLAlchemy ORM |

## Autor: Luis Mora

Desarrollado para el curso de Arquitectura de Software.
