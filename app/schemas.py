from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# --- Produtos ---
class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    in_stock: bool = True

class ProductResponse(ProductCreate):
    id: int
    class Config:
        from_attributes = True

# --- Clientes ---
class ClientCreate(BaseModel):
    name: str
    email: str
    phone: str

class ClientResponse(ClientCreate):
    id: int
    class Config:
        from_attributes = True

# --- Vendas ---
class SaleCreate(BaseModel):
    client_id: int
    total_amount: float
    status: str = "Pendente"

class SaleResponse(SaleCreate):
    id: int
    date: datetime
    # Aqui usamos um truque para retornar o nome do cliente junto com a venda
    # Para simplificar, vamos retornar apenas os dados básicos por enquanto
    class Config:
        from_attributes = True