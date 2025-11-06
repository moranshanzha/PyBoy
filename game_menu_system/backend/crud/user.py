from sqlalchemy.orm import Session
from .. import models, schemas, security
from typing import List, Optional

class UserCRUD:
    def get_user(self, db: Session, user_id: int) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.id == user_id).first()

    def get_user_by_email(self, db: Session, email: str) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.email == email).first()

    def get_user_by_username(self, db: Session, username: str) -> Optional[models.User]:
        return db.query(models.User).filter(models.User.username == username).first()

    def get_users(self, db: Session, skip: int = 0, limit: int = 100) -> List[models.User]:
        return db.query(models.User).offset(skip).limit(limit).all()

    def create_user(self, db: Session, user: schemas.UserCreate) -> models.User:
        hashed_password = security.get_password_hash(user.password)
        db_user = models.User(
            email=user.email,
            username=user.username,
            hashed_password=hashed_password,
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    def update_user(self, db: Session, user_id: int, user: schemas.UserUpdate) -> Optional[models.User]:
        db_user = self.get_user(db, user_id)
        if db_user:
            update_data = user.dict(exclude_unset=True)
            if "password" in update_data:
                update_data["hashed_password"] = security.get_password_hash(update_data.pop("password"))
            for field, value in update_data.items():
                setattr(db_user, field, value)
            db.commit()
            db.refresh(db_user)
        return db_user

    def delete_user(self, db: Session, user_id: int) -> Optional[models.User]:
        db_user = self.get_user(db, user_id)
        if db_user:
            db.delete(db_user)
            db.commit()
        return db_user

    def authenticate_user(self, db: Session, username: str, password: str) -> Optional[models.User]:
        user = self.get_user_by_email(db, username) or self.get_user_by_username(db, username)
        if not user:
            return None
        if not security.verify_password(password, user.hashed_password):
            return None
        return user

    def verify_user_email(self, db: Session, user_id: int) -> Optional[models.User]:
        db_user = self.get_user(db, user_id)
        if db_user:
            db_user.is_verified = True
            db.commit()
            db.refresh(db_user)
        return db_user

user = UserCRUD()
