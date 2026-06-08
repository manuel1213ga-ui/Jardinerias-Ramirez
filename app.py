from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ========================================================
# 1. INICIALIZAR LA BASE DE DATOS
# ========================================================
def inicializar_bd():
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    # Creamos la tabla con las 7 columnas que requiere tu index.html y panel.html
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        precio REAL NOT NULL,
        descripcion TEXT,
        categoria TEXT NOT NULL,
        imagen TEXT,
        stock INTEGER DEFAULT 0
    )
    """)
    conn.commit()
    conn.close()

# Se ejecuta al encender el servidor para asegurar que la BD exista
inicializar_bd()


# ========================================================
# 2. RUTA PRINCIPAL - TIENDA (CON BUSCADOR)
# ========================================================
@app.route("/")
def inicio():
    busqueda = request.args.get("busqueda", "")
    
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    
    if busqueda:
        # Busca cualquier coincidencia en nombre, descripción o categoría
        cursor.execute("""
            SELECT * FROM productos 
            WHERE nombre LIKE ? OR descripcion LIKE ? OR categoria LIKE ?
        """, (f"%{busqueda}%", f"%{busqueda}%", f"%{busqueda}%"))
    else:
        # Si no hay búsqueda, trae todos los productos
        cursor.execute("SELECT * FROM productos")
        
    lista_productos = cursor.fetchall()
    conn.close()
    
    return render_template("index.html", productos=lista_productos)


# ========================================================
# 3. PANEL DE ADMINISTRACIÓN Y LOGIN
# ========================================================
@app.route("/admin", methods=["GET", "POST"])
def admin():
    # Traemos los productos de la BD para mostrarlos en la tabla del panel
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos ORDER BY id DESC")
    lista_productos = cursor.fetchall()
    conn.close()

    if request.method == "POST":
        usuario = request.form.get("usuario")
        password = request.form.get("password")

        if usuario == "admin" and password == "1234":
            # Si el login es correcto, muestra el panel con la tabla llena
            return render_template("panel.html", productos=lista_productos)
        
        return "<h1>Usuario o contraseña incorrectos</h1><a href='/admin'>Volver a intentar</a>"

    # Si entran por GET, les mostramos la página de login
    # Nota: Asegúrate de tener un archivo 'login.html' en tus templates
    return render_template("login.html")


# ========================================================
# 4. ACCIONES DEL PANEL (AGREGAR, ELIMINAR, EDITAR)
# ========================================================

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"]
    precio = float(request.form["precio"])
    descripcion = request.form["descripcion"]
    categoria = request.form["categoria"]
    imagen = request.form["imagen"]
    stock = int(request.form["stock"])

    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO productos (nombre, precio, descripcion, categoria, imagen, stock)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, precio, descripcion, categoria, imagen, stock))
    conn.commit()
    conn.close()

    print(f"✅ Producto agregado con éxito: {nombre}")
    
    # Redirige de vuelta a la vista del login/panel para actualizar la tabla
    return redirect(url_for('admin'))


@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    
    print(f"❌ Producto con ID {id} eliminado.")
    return redirect(url_for('admin'))


@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()
    
    if request.method == "POST":
        # Captura los datos editados desde el formulario de edición
        nombre = request.form["nombre"]
        precio = float(request.form["precio"])
        descripcion = request.form["descripcion"]
        categoria = request.form["categoria"]
        imagen = request.form["imagen"]
        stock = int(request.form["stock"])
        
        cursor.execute("""
            UPDATE productos 
            SET nombre=?, precio=?, descripcion=?, categoria=?, imagen=?, stock=?
            WHERE id=?
        """, (nombre, precio, descripcion, categoria, imagen, stock, id))
        conn.commit()
        conn.close()
        
        return redirect(url_for('admin'))
    
    # Si es GET, busca el producto para rellenar los campos en una plantilla de edición
    cursor.execute("SELECT * FROM productos WHERE id = ?", (id,))
    producto = cursor.fetchone()
    conn.close()
    
    # Renderiza una vista sencilla para editar (puedes crear 'editar.html' clonando el panel)
    return render_template("editar.html", p=producto)


if __name__ == "__main__":
    app.run(debug=True)