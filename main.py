# app/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.database import get_connection, init_db
from app.models.schemas import VentaCreate
from app.services.ventas import crear_venta

app = FastAPI(title="Sistema Inventario")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

@app.get("/clientes")
def listar_clientes():
    conn = get_connection()
    clientes = conn.execute("SELECT * FROM clientes").fetchall()
    conn.close()
    return [dict(c) for c in clientes]

@app.get("/productos")
def listar_productos():
    conn = get_connection()
    productos = conn.execute("SELECT * FROM productos").fetchall()
    conn.close()
    return [dict(p) for p in productos]

@app.post("/ventas")
def registrar_venta(data: VentaCreate):
    try:
        return crear_venta(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/ventas")
def listar_ventas():
    conn = get_connection()
    ventas = conn.execute("""
        SELECT v.id, v.fecha, v.total, c.nombre as cliente
        FROM ventas v JOIN clientes c ON v.cliente_id = c.id
        ORDER BY v.id DESC
    """).fetchall()
    conn.close()
    return [dict(v) for v in ventas]