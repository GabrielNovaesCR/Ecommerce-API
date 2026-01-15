from pydantic import BaseModel
from typing import Optional

# O que o usuário envia para criar um produto
class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    in_stock: bool = True

# O que a API devolve para o usuário (inclui o ID gerado pelo banco)
class ProductResponse(ProductCreate):
    id: int

    class Config:
        # Permite que o Pydantic leia dados do SQLAlchemy
        from_attributes = True