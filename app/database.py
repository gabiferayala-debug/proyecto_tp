# app/database.py
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "ventas.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            telefono TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL CHECK(precio > 0),
            stock INTEGER NOT NULL CHECK(stock >= 0)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            fecha TEXT NOT NULL DEFAULT (datetime('now','localtime')),
            total REAL NOT NULL CHECK(total >= 0),
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS detalle_venta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venta_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL CHECK(cantidad > 0),
            precio_unitario REAL NOT NULL CHECK(precio_unitario > 0),
            FOREIGN KEY (venta_id) REFERENCES ventas(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
    """)

    conn.commit()

    if cur.execute("SELECT COUNT(*) FROM clientes").fetchone()[0] == 0:
        cur.execute("INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)",
                    ("Juan Perez", "juan@test.com", "1122334455"))
        cur.execute("INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)",
                    ("Maria Gomez", "maria@test.com", "1199887766"))

    if cur.execute("SELECT COUNT(*) FROM productos").fetchone()[0] == 0:
        cur.execute("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                    ("Notebook", 500000, 10))
        cur.execute("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                    ("Mouse", 15000, 50))
        cur.execute("INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
                    ("Teclado", 30000, 25))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Base creada OK")