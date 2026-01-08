// SGV-APS - JavaScript del Cliente
// CAPA DE PRESENTACIÓN (Cliente) - Solo consume la API mediante fetch()

const API_URL = 'http://localhost:8000/api';

// ==================== PRODUCTOS ====================

async function crearProducto(event) {
    event.preventDefault();

    const producto = {
        tipo: document.getElementById('tipo').value,
        diseno: document.getElementById('diseno').value,
        materiales: document.getElementById('materiales').value,
        precio: parseFloat(document.getElementById('precio').value),
        stock: parseInt(document.getElementById('stock').value),
        artesana: document.getElementById('artesana').value,
        destacado: document.getElementById('destacado').checked
    };

    try {
        const response = await fetch(`${API_URL}/productos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(producto)
        });

        if (response.ok) {
            mostrarMensaje('Producto creado exitosamente', 'exito');
            document.getElementById('formProducto').reset();
            cargarProductos();
        } else {
            mostrarMensaje('Error al crear producto', 'error');
        }
    } catch (error) {
        mostrarMensaje('Error de conexión', 'error');
    }
}

async function cargarProductos() {
    try {
        const response = await fetch(`${API_URL}/productos`);
        const productos = await response.json();

        const tabla = document.getElementById('tablaProductos');
        if (!tabla) return;

        tabla.innerHTML = '';

        productos.forEach(p => {
            tabla.innerHTML += `
                <tr>
                    <td>${p.id}</td>
                    <td>${p.tipo}</td>
                    <td>${p.diseno}</td>
                    <td>${p.materiales}</td>
                    <td>$${p.precio.toFixed(2)}</td>
                    <td>${p.stock}</td>
                    <td>${p.artesana}</td>
                    <td>${p.destacado ? 'Si' : 'No'}</td>
                </tr>
            `;
        });
    } catch (error) {
        console.error('Error cargando productos:', error);
    }
}

async function cargarProductosDestacados() {
    try {
        const response = await fetch(`${API_URL}/productos/destacados`);
        const productos = await response.json();

        const tabla = document.getElementById('tablaDestacados');
        if (!tabla) return;

        tabla.innerHTML = '';

        productos.forEach(p => {
            tabla.innerHTML += `
                <tr>
                    <td>${p.id}</td>
                    <td>${p.tipo}</td>
                    <td>${p.diseno}</td>
                    <td>$${p.precio.toFixed(2)}</td>
                    <td>${p.artesana}</td>
                </tr>
            `;
        });
    } catch (error) {
        console.error('Error cargando productos destacados:', error);
    }
}

// ==================== PEDIDOS ====================

async function crearPedido(event) {
    event.preventDefault();

    const productosSeleccionados = Array.from(
        document.getElementById('productosSelect').selectedOptions
    ).map(opt => parseInt(opt.value));

    if (productosSeleccionados.length === 0) {
        mostrarMensaje('Seleccione al menos un producto', 'error');
        return;
    }

    const pedido = {
        cliente: document.getElementById('cliente').value,
        tipo_cliente: document.getElementById('tipoCliente').value,
        productos_ids: productosSeleccionados,
        forma_pago: document.getElementById('formaPago').value
    };

    try {
        const response = await fetch(`${API_URL}/pedidos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(pedido)
        });

        if (response.ok) {
            mostrarMensaje('Pedido creado exitosamente', 'exito');
            document.getElementById('formPedido').reset();
            cargarPedidos();
        } else {
            mostrarMensaje('Error al crear pedido', 'error');
        }
    } catch (error) {
        mostrarMensaje('Error de conexión', 'error');
    }
}

async function cargarPedidos() {
    try {
        const response = await fetch(`${API_URL}/pedidos`);
        const pedidos = await response.json();

        const tabla = document.getElementById('tablaPedidos');
        if (!tabla) return;

        tabla.innerHTML = '';

        pedidos.forEach(p => {
            tabla.innerHTML += `
                <tr>
                    <td>${p.id}</td>
                    <td>${p.cliente}</td>
                    <td>${p.tipo_cliente}</td>
                    <td>${p.productos_ids}</td>
                    <td>${p.estado}</td>
                    <td>${p.forma_pago}</td>
                    <td>$${p.monto_total.toFixed(2)}</td>
                </tr>
            `;
        });
    } catch (error) {
        console.error('Error cargando pedidos:', error);
    }
}

async function cargarProductosEnSelect() {
    try {
        const response = await fetch(`${API_URL}/productos`);
        const productos = await response.json();

        const select = document.getElementById('productosSelect');
        if (!select) return;

        select.innerHTML = '';

        productos.forEach(p => {
            select.innerHTML += `<option value="${p.id}">${p.tipo} - ${p.diseno} ($${p.precio.toFixed(2)})</option>`;
        });
    } catch (error) {
        console.error('Error cargando productos para select:', error);
    }
}

// ==================== EVENTOS ====================

async function crearEvento(event) {
    event.preventDefault();

    const evento = {
        nombre: document.getElementById('nombre').value,
        fecha: document.getElementById('fecha').value,
        descripcion: document.getElementById('descripcion').value
    };

    try {
        const response = await fetch(`${API_URL}/eventos`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(evento)
        });

        if (response.ok) {
            mostrarMensaje('Evento registrado exitosamente', 'exito');
            document.getElementById('formEvento').reset();
            cargarEventos();
        } else {
            mostrarMensaje('Error al registrar evento', 'error');
        }
    } catch (error) {
        mostrarMensaje('Error de conexión', 'error');
    }
}

async function cargarEventos() {
    try {
        const response = await fetch(`${API_URL}/eventos`);
        const eventos = await response.json();

        const tabla = document.getElementById('tablaEventos');
        if (!tabla) return;

        tabla.innerHTML = '';

        eventos.forEach(e => {
            tabla.innerHTML += `
                <tr>
                    <td>${e.id}</td>
                    <td>${e.nombre}</td>
                    <td>${e.fecha}</td>
                    <td>${e.descripcion}</td>
                </tr>
            `;
        });
    } catch (error) {
        console.error('Error cargando eventos:', error);
    }
}

// ==================== UTILIDADES ====================

function mostrarMensaje(texto, tipo) {
    const mensajeDiv = document.getElementById('mensaje');
    if (mensajeDiv) {
        mensajeDiv.textContent = texto;
        mensajeDiv.className = `mensaje ${tipo}`;
        setTimeout(() => {
            mensajeDiv.textContent = '';
            mensajeDiv.className = '';
        }, 3000);
    }
}
