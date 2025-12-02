from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel


app = FastAPI()
class User(BaseModel):
    id : int
    name : str
    age : int
user_db:dict[int, User] = {}
@app.get("/")
def read():
    return {"Hello":"TO jest moje FastApi"}
@app.post("/users",status_code=status.HTTP_201_CREATED)
def read_users(user:User):
    if user.id in user_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail = f"Użytkownik o id={user.id} już istnieje"
        )
    user_db[user.id] = user
    return user
@app.get("/users/{user_id}")
def get_user(user_id:int):
    user = user_db.get(user_id)
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Użytkownik o id={user_id} nie istnieje"
        )
    return user
@app.get("/users")
def list_users():
    return list(user_db.values())
@app.put("/users/{user_id}")
def update_user(user_id:int, user: User):
    if user_id not in user_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Użytkownik o id={user_id} nie istnieje"
        )
    if user.id not in user_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID w ścieżce i w body muszą być takie same"
        )
    user_db[user_id] = user
    return user
@app.delete("users/{user_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id:int):
    if user_id not in user_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Nie ma takiego użytkownika o id {user_id}"
        )
    del user_db[user_id]
    return