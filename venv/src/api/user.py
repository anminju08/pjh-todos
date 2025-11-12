#user.py
from fastapi import APIRouter

router = APIRouter(prefix="/users")

@router.post("/sign-up", status_code=201)
def user_sign_up_handler("/sign-up", status_code=201):
    #1. request body(username, password)
    #2. password -> hashing -> hashed_password
    #3. User(username, hashed_password)
    #4. user -> db save
    #5. return user(id, username)
		return True