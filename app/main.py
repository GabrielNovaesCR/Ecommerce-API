from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, database

# Cria as tabelas no banco de dados automaticamente
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Minha Loja API")

# --- ROTAS ---

# Rota para CRIAR produto (POST)
@app.post("/products/", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(database.get_db)):
    # Converte o Schema (Pydantic) para Model (SQLAlchemy)
    db_product = models.Product(**product.dict())
    
    db.add(db_product)      # Adiciona na sessão
    db.commit()             # Salva no banco
    db.refresh(db_product)  # Atualiza com o ID gerado
    return db_product

# Rota para LISTAR produtos (GET)
@app.get("/products/", response_model=List[schemas.ProductResponse])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    products = db.query(models.Product).offset(skip).limit(limit).all()
    return products

# Rota para PEGAR UM produto (GET)
@app.get("/products/{product_id}", response_model=schemas.ProductResponse)
def read_product(product_id: int, db: Session = Depends(database.get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return product