from fastapi import FastAPI, Depends, Response, HTTPException
from models import Produto
from auth import create_access_token, verify_token

app = FastAPI(
    title="My API",
    description="This is a sample API using FastAPI."
)

# Mocks
produtos = []
usuarios = ["mathias", "ana", "carlos"]

@app.get("/")
async def read_root():
    return {"Hello": "World"}


# Autenticação
@app.post("/login")
async def login(username: str, response: Response):
    if username in usuarios:
        if username == "mathias":
            role = "admin"
        else:
            role = "user"
        token = create_access_token({"username": username, "role": role})
        response.set_cookie(key="token", value=token, httponly=True)
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Usuário não autorizado")


@app.get("/produtos")
@app.get("/produtos/")
async def get_produtos():
    return produtos


@app.post("/produtos")
async def create_produto(produto: Produto, user=Depends(verify_token)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Acesso negado")
    
    produtos.append(produto)
    return produto