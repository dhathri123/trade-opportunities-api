from fastapi import Header, HTTPException
import jwt
import time

SECRET_KEY = "trade-secret-key"
ALGORITHM = "HS256"

def verify_token(authorization: str = Header(...)):
    try:
        scheme, token = authorization.split()
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload["exp"] < time.time():
            raise HTTPException(status_code=401, detail="Token expired")
        return payload
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
