from jose import jwt, JWTError
from fastapi import Cookie, HTTPException
from datetime import datetime, timedelta

SECRET_KEY = "your_secret_key"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    dados = data.copy()
    dados["exp"] = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    return jwt.encode(dados, SECRET_KEY, algorithm=ALGORITHM)

async def verify_token(token: str = Cookie(None)):
    if token is None:
        raise HTTPException(status_code=403, detail="Token não fornecido")
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=403, detail="Token inválido")
    
#token = create_access_token({"username": "mathias", "role": "admin"})
#print("Token correto:", token)
#new_token = input("Novo token: ")
#print(verify_token(new_token))