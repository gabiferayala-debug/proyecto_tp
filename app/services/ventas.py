# app/services/ventas.py
from app.database import get_connection
from app.models.schemas import VentaCreate

def crear_venta(data: VentaCreate):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cliente = cur.execute(
            "SELECT * FROM clientes WHERE id = ?", (data.cliente_id,)
        ).fetchone()
        if not cliente:
            raise ValueError("Cliente no encontrado")

        total = 0
        items_validados = []

        for item in data.items:
            prod = cur.execute(
                "SELECT * FROM productos WHERE id = ?", (item.producto_id,)
            ).fetchone()
            if not prod:
                raise ValueError(f"Producto {item.producto_id} no encontrado")
            if prod["stock"] < item.cantidad:
                raise ValueError(f"Stock insuficiente para {prod['nombre']}. Stock: {prod['stock']}")

            subtotal = prod["precio"] * item.cantidad
            total += subtotal
            items_validados.append((prod, item.cantidad, prod["precio"]))

        cur.execute(
            "INSERT INTO ventas (cliente_id, total) VALUES (?, ?)",
            (data.cliente_id, total)
        )
        venta_id = cur.lastrowid

        for prod, cantidad, precio in items_validados:
            cur.execute(
                "INSERT INTO detalle_venta (venta_id, producto_id, cantidad, precio_unitario) VALUES (?, ?, ?, ?)",
                (venta_id, prod["id"], cantidad, precio)
            )
            cur.execute(
                "UPDATE productos SET stock = stock - ? WHERE id = ?",
                (cantidad, prod["id"])
            )

        conn.commit()
        return {"venta_id": venta_id, "total": total, "mensaje": "Venta creada OK"}

    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()