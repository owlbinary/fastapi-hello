import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

USERS_URL = "https://dummyjson.com/users"

app = FastAPI()


class User(BaseModel):
    id: int
    firstName: str
    lastName: str
    email: str
    gender: str


@app.get("/")
def hello_world() -> dict[str, str]:
    return {"message": "Hello World"}


@app.get("/users")
def list_users() -> list[User]:
    try:
        response = httpx.get(USERS_URL, timeout=10)
        response.raise_for_status()
    except httpx.HTTPError as error:
        raise HTTPException(status_code=502, detail="Users service unavailable") from error

    return [User(**user) for user in response.json()["users"]]
