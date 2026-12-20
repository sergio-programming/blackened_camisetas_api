from fastapi import APIRouter, HTTPException, Path, status, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database.database import get_db
from app.schemas.user import User, UserCreate, UserUpdate, UserResponse
from app.repositories.user_repository import UserRepository
from blackened_camisetas_api.app.repositories import user_repository


router = APIRouter(prefix="/api/users", tags=["users"])

@router.get("/", response_model=list[User])
def get_users(db: Session = Depends(get_db)):
    try:
        user_repository = UserRepository(db)
        users = user_repository.get_users()
        return users
    except SQLAlchemyError as e:
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )

@router.get("/{user_id}", response_model=User)
def get_user_by_id(
    user_id: int = Path(..., ge=1, title="Id del usuario"),
    db: Session = Depends(get_db)
):
    try:
        user_repository = UserRepository(db)
        user = user_repository.get_user_by_id(user_id)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )

        return user
    except SQLAlchemyError as e:
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )

@router.get("/by-email/{user_email}", response_model=User)
def get_user_by_email(
    user_email: str,
    db: Session = Depends(get_db)
):
    try:
        user_repository = UserRepository(db)
        user = user_repository.get_user_by_email(user_email)

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )

        return user
    except SQLAlchemyError as e:
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        # user_repository = UserRepository(db)
        # user_exits = user_repository.get_user_by_email(data.email)
        pass
    except Exception as e:
        raise e