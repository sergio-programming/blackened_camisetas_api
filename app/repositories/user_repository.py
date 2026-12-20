from datetime import datetime, timezone

from sqlalchemy import delete, select, update
from sqlalchemy.orm import Session
from app.models.user import UserDB
from app.schemas.user import UserCreate, UserUpdate

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_users(self) -> list[UserDB]:
        return self.db.execute(select(UserDB)).scalars().all()

    def get_user_by_id(self, user_id: int) -> UserDB | None:
        return self.db.execute(select(UserDB).where(UserDB.id == user_id)).scalar_one_or_none()

    def get_user_by_email(self, email: str) -> UserDB | None:
        return self.db.execute(select(UserDB).where(UserDB.email == email)).scalar_one_or_none()

    def create_user(self, data: UserCreate) -> UserDB:
        created_user = UserDB(
            email=data.email,
            full_name=data.full_name,
            document_number=data.document_number,
            password=data.password,
            role=data.role
        )
        self.db.add(created_user)
        self.db.commit()
        self.db.refresh(created_user)
        return created_user

    def update_user(self, data: UserUpdate, user_id: int) -> UserDB | None:
        stmt = (
            update(UserDB)
            .where(UserDB.id == user_id)
            .values(**data.model_dump(exclude_unset=True), updated_at=datetime.now(timezone.utc))
            .returning(UserDB)
        )
        updated_user = self.db.execute(stmt).scalar_one_or_none()
        self.db.commit()
        return updated_user

    def delete_user(self, user_id: int) -> UserDB | None:
        stmt = (
            delete(UserDB)
            .where(UserDB.id == user_id)
            .returning(UserDB)
        )
        deleted_user = self.db.execute(stmt).scalar_one_or_none()
        self.db.commit()
        return deleted_user