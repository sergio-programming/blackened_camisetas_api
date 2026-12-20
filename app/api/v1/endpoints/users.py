from fastapi import APIRouter, HTTPException, Path, status, Depends
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database.database import get_db
from app.schemas.user import User, UserCreate, UserUpdate, UserResponse
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password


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
        user_repository = UserRepository(db)
        user_exists = user_repository.get_user_by_email(data.email)

        if user_exists:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe un usuario con este email"
            )

        data.password = hash_password(data.password)

        created_user = user_repository.create_user(data)

        return {
            "message": "Usuario creado correctamente",
            "user": created_user
        }
        
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )

@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    data: UserUpdate,
    user_id: int = Path(..., ge=1, title="Id del usuario"),
    db: Session = Depends(get_db)
):
    try:
        user_repository = UserRepository(db)
        updated_user = user_repository.update_user(data, user_id)

        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )

        return {
            "message": "Usuario actualizado correctamente",
            "user": updated_user
        }
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )

@router.delete("/{user_id}", response_model=UserResponse)
def delete_user(
    user_id: int = Path(..., ge=1, title="Id del usuario"),
    db: Session = Depends(get_db)
):
    try:
        user_repository = UserRepository(db)
        deleted_user = user_repository.delete_user(user_id)

        if deleted_user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Usuario no encontrado"
            )

        return {
            "message": "Usuario eliminado correctamente",
            "user": deleted_user
        }
    except SQLAlchemyError as e:
        db.rollback()
        print(f"Database Error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error de base de datos"
        )