import sqlite3

def meter_productos_iniciales():
    conn = sqlite3.connect("jardin.db")
    cursor = conn.cursor()

    # Catálogo ampliado para Jardinería Ramírez (22 productos en total)
    productos = [
        # === 1. FLORES ===
        ("Rosa Roja Clásica", 45.0, "Rosa roja ideal para regalar o plantar en jardín directo, requiere sol.", "Flores", "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=500", 15),
        ("Girasol Grande", 35.0, "Girasol de tallo alto, perfecto para dar luz a exteriores.", "Flores", "https://images.unsplash.com/photo-1597848212624-a19eb35e2651?w=500", 20),
        ("Orquídea Phalaenopsis", 380.0, "Orquídea exótica color morado en maceta. Regalo elegante para interiores.", "Flores", "https://images.unsplash.com/photo-1525310072745-f49212b5ac6d?w=500", 6),
        ("Tulipanes Holandeses", 180.0, "Ramo de 10 tulipanes de colores variados en maceta temporal.", "Flores", "https://images.unsplash.com/photo-1520763185298-1b434c919102?w=500", 10),
        ("Hortensia Azul", 160.0, "Planta con abundantes flores en forma de bola color azul/violáceo. Sombra.", "Flores", "https://images.unsplash.com/photo-1567306226416-28f0efdc88ce?w=500", 8),

        # === 2. PLANTAS ===
        ("Cuna de Moisés", 120.0, "Planta de interior elegante con hojas verdes brillantes y flores blancas.", "Plantas", "https://images.unsplash.com/photo-1614594975525-e45190c55d0b?w=500", 10),
        ("Monstera Deliciosa", 250.0, "También conocida como Costilla de Adán. Planta tropical de tendencia.", "Plantas", "https://images.unsplash.com/photo-1614594975525-e45190c55d0b?w=500", 8),
        ("Suculenta Echeveria", 25.0, "Planta pequeña de sol o semisombra, requiere muy poca agua.", "Plantas", "https://images.unsplash.com/photo-1520302832675-a099db7bcd09?w=500", 40),
        ("Árbol de la Abundancia", 95.0, "Pequeño arbusto tipo bonsái, ideal para interior o terrazas.", "Plantas", "https://images.unsplash.com/photo-1598880940375-4a4eb876d1d0?w=500", 14),
        ("Cactus Órgano Mini", 40.0, "Cactus decorativo de escritorio, ideal para lugares con mucha luz.", "Plantas", "https://images.unsplash.com/photo-1508557555469-63300a1e621d?w=500", 25),
        ("Limonero Enano", 320.0, "Árbol frutal enano en maceta listo para dar limones en tu patio.", "Plantas", "https://images.unsplash.com/photo-1596547609652-9cf5d8d76921?w=500", 5),

        # === 3. MACETAS ===
        ("Maceta de Barro Clásica", 60.0, "Maceta tradicional de arcilla número 5, excelente porosidad.", "Macetas", "https://images.unsplash.com/photo-1581781890123-288bc5f228cb?w=500", 25),
        ("Maceta Cerámica Blanca", 140.0, "Maceta moderna de cerámica minimalista con plato de drenaje.", "Macetas", "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=500", 12),
        ("Maceta Colgante de Fibra", 110.0, "Maceta hecha de fibra de coco con cadenas de metal para colgar.", "Macetas", "https://images.unsplash.com/photo-1592150621744-aca64f48394a?w=500", 15),
        ("Maceta de Plástico Terracota", 20.0, "Maceta económica y ligera de plástico resistente para cultivo rápido.", "Macetas", "https://images.unsplash.com/photo-1604762524889-3e2fec4956b5?w=500", 50),

        # === 4. FERTILIZANTES ===
        ("Fertilizante Universal Líquido", 85.0, "Nutrientes esenciales para todo tipo de plantas y flores (500ml).", "Fertilizantes", "https://images.unsplash.com/photo-1592417817098-8f3d6eb19675?w=500", 18),
        ("Humus de Lombriz 1Kg", 50.0, "Abono orgánico premium para enriquecer la tierra de tus macetas.", "Fertilizantes", "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=500", 30),
        ("Enraizador en Polvo", 75.0, "Polvo especial para acelerar el crecimiento de raíces en esquejes.", "Fertilizantes", "https://images.unsplash.com/photo-1592417817098-8f3d6eb19675?w=500", 12),

        # === 5. DECORACIÓN / HERRAMIENTAS ===
        ("Piedra Blanca Decorativa", 45.0, "Bolsa de 2kg de piedra blanca pulida para cubrir superficies.", "Decoración", "https://images.unsplash.com/photo-1533460004989-cef01064af7e?w=500", 15),
        ("Tierra Preparada Premium 5Kg", 90.0, "Tierra negra mezclada con perlita y nutrientes listas para sembrar.", "Decoración", "https://images.unsplash.com/photo-1585320806297-9794b3e4eeae?w=500", 22),
        ("Regadera de Metal Vintage", 210.0, "Regadera estética de acero galvanizado con capacidad de 2 litros.", "Decoración", "https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=500", 7),
        ("Set de Herramientas Mini", 130.0, "Incluye mini pala, rastrillo y palita de mano para cuidar suculentas.", "Decoración", "https://images.unsplash.com/photo-1416879595882-3373a0480b5b?w=500", 10)
    ]

    # Insertamos los productos asegurándonos de no duplicar por nombre
    for p in productos:
        cursor.execute("SELECT id FROM productos WHERE nombre = ?", (p[0],))
        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO productos (nombre, precio, descripcion, categoria, imagen, stock)
                VALUES (?, ?, ?, ?, ?, ?)
            """, p)
            print(f"Agregado: {p[0]}")

    conn.commit()
    conn.close()
    print("\n¡Catálogo extendido con éxito a 22 productos, bro! 😎🌿")

if __name__ == "__main__":
    meter_productos_iniciales()