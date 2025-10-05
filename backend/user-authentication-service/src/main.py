from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()

# Placeholder for user database
fake_users_db = {
    "testuser": {
        "username": "testuser",
        "hashed_password": "hashedsecret", # In a real app, hash this properly
        "email": "test@example.com",
        "full_name": "Test User",
        "disabled": False,
    }
}

class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None

class UserInDB(User):
    hashed_password: str

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_user(username: str):
    if username in fake_users_db:
        return UserInDB(**fake_users_db[username])

async def authenticate_user(username: str, password: str):
    user = get_user(username)
    if not user:
        return False
    # In a real app, verify hashed password
    if password != "secret": # Simplified for example
        return False
    return user

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    user = get_user(token) # Simplified: token is username for this example
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

@app.post("/token")
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = await authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # In a real app, generate a JWT token
    return {"access_token": user.username, "token_type": "bearer"}

@app.get("/users/me/", response_model=User)
async def read_users_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user

@app.get("/")
async def read_root():
    return {"message": "User Authentication Service is running!"}

