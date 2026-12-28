from dataclasses import dataclass

from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException,status,FastAPI

users:list[dict]=[
    {
    'email':'',
    'password':''
    },
    {
    'email':'',
    'password':''
    }
    ]
oauth_scheem=OAuth2PasswordBearer(tokenUrl='/login')
def check_current_user(bearer:OAuth2PasswordBearer):
    pass
app=FastAPI()

class User:
    email:str
    password:str

@app.post('/login')

def login(user:User):
    pass

@app.get('/current')
def current(token:str):
    pass