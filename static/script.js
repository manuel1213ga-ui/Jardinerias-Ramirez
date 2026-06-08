let carrito = [];

/* 1. MOSTRAR Y CERRAR EL CARRITO */
function mostrarCarrito() {
    document.getElementById("carrito").style.display = "block";
}

function cerrarCarrito() {
    document.getElementById("carrito").style.display = "none";
}

/* 2. AGREGAR PRODUCTO CON DATOS DEL HTML */
function agregarCarrito(boton, id) {
    // Buscamos la tarjeta (.card) que contiene a este botón
    const tarjeta = boton.closest(".card");
    
    // Extraemos el texto del h3 (Nombre) y de la clase .precio
    const nombre = tarjeta.querySelector("h3").innerText;
    let precioTexto = tarjeta.querySelector(".precio").innerText;
    
    // Limpiamos el signo de $ para dejar solo el número
    let precio = parseFloat(precioTexto.replace("$", ""));

    // Verificamos si ya está en el carrito
    let productoExistente = carrito.find(item => item.id === id);

    if (productoExistente) {
        productoExistente.cantidad += 1;
    } else {
        carrito.push({
            id: id,
            nombre: nombre,
            precio: precio,
            cantidad: 1
        });
    }

    // Dibujamos el carrito y lo abrimos
    renderizarCarrito();
    mostrarCarrito();
}

/* 3. DIBUJAR LOS PRODUCTOS EN EL CARRITO */
function renderizarCarrito() {
    const listaCarrito = document.getElementById("listaCarrito");
    const totalElemento = document.getElementById("total");
    
    listaCarrito.innerHTML = "";
    let totalGeneral = 0;

    if (carrito.length === 0) {
        listaCarrito.innerHTML = "<p>Tu carrito está vacío.</p>";
        totalElemento.innerText = "$0";
        return;
    }

    carrito.forEach((item, index) => {
        let subtotal = item.precio * item.cantidad;
        totalGeneral += subtotal;

        listaCarrito.innerHTML += `
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; border-bottom: 1px solid #eee; padding-bottom: 5px;">
                <div>
                    <h4 style="margin: 0;">${item.nombre}</h4>
                    <small>${item.cantidad}x - $${item.precio} c/u</small>
                </div>
                <div>
                    <span style="font-weight: bold; margin-right: 10px;">$${subtotal}</span>
                    <button onclick="eliminarDelCarrito(${index})" style="background: red; color: white; border: none; padding: 2px 8px; border-radius: 4px; cursor: pointer;">X</button>
                </div>
            </div>
        `;
    });

    totalElemento.innerText = `$${totalGeneral}`;
}

/* 4. ELIMINAR DEL CARRITO */
function eliminarDelCarrito(index) {
    if (carrito[index].cantidad > 1) {
        carrito[index].cantidad -= 1;
    } else {
        carrito.splice(index, 1);
    }
    renderizarCarrito();
}
/* 5. FILTRAR POR CATEGORÍAS */
function filtrarProductos(categoria) {
    const tarjetas = document.querySelectorAll(".container .card");
    
    tarjetas.forEach(tarjeta => {
        const catTarjeta = tarjeta.getAttribute("data-categoria");
        
        if (categoria === "todos" || catTarjeta === categoria) {
            tarjeta.style.display = "block";
        } else {
            tarjeta.style.display = "none";
        }
    });
}