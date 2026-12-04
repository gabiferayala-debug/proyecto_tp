# app/models/schemas.py
from pydantic import BaseModel, EmailStr, Field
from typing import List

# --- CLIENTE ---
class ClienteCreate(BaseModel):
    nombre: str = Field(..., min_length=2)
    email: EmailStr
    telefono: str | None = None

# --- PRODUCTO ---
class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=2)
    precio: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

# --- VENTA ---
class VentaItem(BaseModel):
    producto_id: int
    cantidad: int = Field(..., gt=0)

class VentaCreate(BaseModel):
    cliente_id: int
    items: List[VentaItem] = Field(..., min_length=1)