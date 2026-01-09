# Basic CRUD FastAPI

from fastapi import FastAPI, Path, HTTPException, status
from pydantic import BaseModel
from typing import Annotated

app = FastAPI()

# sample database(dictionary)
users = {
    1: { "name": "WPawz",
         "age": 35,
         "website": "www.westpawz.com",
         "job": "CEO"
    }
}

# pydantic model to create a user
class User(BaseModel):
    name: str
    age: int
    website: str
    job: str

"""
    Pydantic model to update user.
    It contains the elemnts that need to be updated and displayed.
    If there's nothing to change, output None.
"""
class UpdateUser(BaseModel):
    name: str | None = None
    age: int | None = None
    website: str | None = None
    job: str | None = None

# get all elements from the database
@app.get("/users")
async def user() -> dict:
    return users

# get specific eleent from the database
@app.get("/users/{user_id}")
async def get_user(user_id:Annotated[int, Path(..., description="ID you want to get", gt=0, lt=50)]) -> dict:
    """Check if user exists through user_id else return reuested user details"""
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="User not found")
    return users[user_id]

# create new user
@app.post("/users/{user_id}", status_code=201)
async def create_user(user_id:int, user:User) -> dict:
    """Check if user already exists else create one
        model.dump() is used to conver to JSON/dictionary.
        (.dict() is deprecated)"""
    if user_id in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="User already exists")
    users[user_id] = user.model_dump()
    return users[user_id]

# update user
@app.put("/users/{user_id}")
async def update_user(user_id:int, user:UpdateUser) -> dict:
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="User not in here")
    # create user variable
    current_user = users[user_id]

    # Updated profile details
    if user.name is not None:
        current_user["name"] = user.name
    
    if user.age is not None:
        current_user["age"] = user.age
    
    if user.website is not None:
        current_user["website"] = user.website
    
    if user.job is not None:
        current_user["job"] = user.job
    
    return current_user

# delete user
@app.delete("/users/{user_id}")
async def delete_user(user_id:int):
    if user_id not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="User not in here")
    # use .pop() to delete user
    deleted_user = users.pop()
    return {"message": f"User {deleted_user} has been deleted"}

# search for a user using the user's name
@app.get("/users/search")
async def search_user(name: str | None=None):
    # check if a name parameter is used
    if name is None:
        return {"message": "A name parameter is required"}
       
    # loop though the values
    for user in users.values():
        # get the name
        if user["name"] == "name":
            return user
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                        detail="User not found")