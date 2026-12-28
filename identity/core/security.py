from pwdlib import PasswordHash
from datetime import datetime, timedelta,timezone
from config import setting
import jwt

password_hasher=PasswordHash.recommended()

def hash_password(pwd:str):
    return password_hasher.hash(pwd)

def verify_password(pwd:str, hashed_pwd:str):
    return password_hasher.verify(pwd, hashed_pwd)

def create_jwt(user_data:dict)->str:
    payload=user_data.copy()
    iat=datetime.now(timezone.utc)
    exp=iat + timedelta(seconds=setting.JWT_EXPIRATION)
    payload.update(
        {
        "iat":iat,
        "exp":exp
        }
    )
    return jwt.encode(payload, setting.JWT_SECRET, setting.JWT_ALGORITHM)

def decode_jwt(token:str)->dict:
    return jwt.decode(token,
                       setting.JWT_SECRET,
                       algorithms=[setting.JWT_ALGORITHM]
                       )

if __name__ == "__main__":
    user_data={
       "sub":"b.tioui@esisa.ac.ma",
       "role":"admin"
       }
   
    token=create_jwt(user_data)
    print(decode_jwt(token))

    """  import secrets
    print(secrets.token_hex(32))
    password:str = "1234"
    hash:str = hash_password(password)
    print(hash)
    print(verify_password(password, hash)) """