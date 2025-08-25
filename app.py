from fastapi import FastAPI
from pydantic import BaseModel

# In-memory user data (dictionary acting like a database)
user_data = {
    1: {"name": "Sriragul", "age": 21},
    2: {"name": "LeoDas", "age": 25} , 
    3 : {"name" : "Afrah","age":21},
    4 : {"name" : "Sathya" , "age" : 25}
}

# Pydantic model for user input validation
class User(BaseModel):
    name: str
    age: int

# Create FastAPI instance
app = FastAPI()

# ✅ GET - Read all users
@app.get("/users")
def get_userinfo():
    return user_data

# ✅ POST - Create a new user
@app.post("/users/{user_id}")
def create_user(user_id: int, input_data: User):
    if user_id in user_data:
        return {"message": "User ID already exists, try a different ID"}
    user_data[user_id] = input_data.model_dump()
    return {"message": "User successfully created", "user": user_data[user_id]}

# ✅ PUT - Update user info
@app.put("/users/{user_id}")
def update_userinfo(user_id: int, input_data: User):
    if user_id in user_data:
        user_data[user_id] = input_data.model_dump()
        return {"message": "User data successfully updated", "user": user_data[user_id]}
    else:
        return {"message": "User not found"}

# ✅ DELETE - Delete user info
@app.delete("/users/{user_id}")
def delete_userinfo(user_id: int):
    if user_id in user_data:
        del user_data[user_id]
        return {"message": "User successfully deleted"}
    else:
        return {"message": "User not found"}
