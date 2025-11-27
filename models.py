from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    preco: float

class Usuario(BaseModel):
    username: str
    role: str

