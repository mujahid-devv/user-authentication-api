

from fastapi import APIRouter, Depends

from app.dependencies import get_current_user
from app.schemas import UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "/me",
    response_model=UserResponse,
)
def get_me(current_user: dict = Depends(get_current_user)) -> UserResponse:

    return UserResponse(id=current_user["id"], email=current_user["email"])
