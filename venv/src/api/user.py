# api/user.py
from fastapi import Depends
from api.todo import router
from database.repository import UserRepository
from schema.request import SignUpRequest
from schema.response import UserSchema
from service.user import UserService
from database.orm import User

@router.post("/sign-up", status_code=201)
def user_sign_up_handler(
    request: SignUpRequest,
    user_service: UserService = Depends(),
    user_repo: UserRepository = Depends(),
):
    # 1. 비밀번호 해싱
    hashed_password: str = user_service.hash_password(
        plain_password=request.password
    )

    # 2. User 객체 생성
    user = User(username=request.username, hashed_password=hashed_password)

    # 3. DB 저장
    user = user_repo.save_user(user=user)

    # 4. 응답 반환
    return UserSchema.from_orm(user)