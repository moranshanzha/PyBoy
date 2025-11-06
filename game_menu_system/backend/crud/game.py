from sqlalchemy.orm import Session
from .. import models, schemas
from typing import List, Optional

class GameCRUD:
    def get_game(self, db: Session, game_id: int) -> Optional[models.Game]:
        return db.query(models.Game).filter(models.Game.id == game_id).first()

    def get_games(self, db: Session, skip: int = 0, limit: int = 100, category_id: Optional[int] = None) -> List[models.Game]:
        query = db.query(models.Game)
        if category_id:
            query = query.filter(models.Game.category_id == category_id)
        return query.offset(skip).limit(limit).all()

    def create_game(self, db: Session, game: schemas.GameCreate) -> models.Game:
        db_game = models.Game(**game.dict())
        db.add(db_game)
        db.commit()
        db.refresh(db_game)
        return db_game

    def update_game(self, db: Session, game_id: int, game: schemas.GameUpdate) -> Optional[models.Game]:
        db_game = self.get_game(db, game_id)
        if db_game:
            update_data = game.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_game, field, value)
            db.commit()
            db.refresh(db_game)
        return db_game

    def delete_game(self, db: Session, game_id: int) -> Optional[models.Game]:
        db_game = self.get_game(db, game_id)
        if db_game:
            db.delete(db_game)
            db.commit()
        return db_game

    def get_game_category(self, db: Session, category_id: int) -> Optional[models.GameCategory]:
        return db.query(models.GameCategory).filter(models.GameCategory.id == category_id).first()

    def get_game_categories(self, db: Session, skip: int = 0, limit: int = 100) -> List[models.GameCategory]:
        return db.query(models.GameCategory).offset(skip).limit(limit).all()

    def create_game_category(self, db: Session, category: schemas.GameCategory) -> models.GameCategory:
        db_category = models.GameCategory(**category.dict())
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category

    def get_user_game_save(self, db: Session, save_id: int) -> Optional[models.UserGameSave]:
        return db.query(models.UserGameSave).filter(models.UserGameSave.id == save_id).first()

    def get_user_game_saves(self, db: Session, user_id: int, game_id: Optional[int] = None, skip: int = 0, limit: int = 100) -> List[models.UserGameSave]:
        query = db.query(models.UserGameSave).filter(models.UserGameSave.user_id == user_id)
        if game_id:
            query = query.filter(models.UserGameSave.game_id == game_id)
        return query.offset(skip).limit(limit).all()

    def create_user_game_save(self, db: Session, save: schemas.UserGameSaveCreate, user_id: int) -> models.UserGameSave:
        db_save = models.UserGameSave(**save.dict(), user_id=user_id)
        db.add(db_save)
        db.commit()
        db.refresh(db_save)
        return db_save

    def update_user_game_save(self, db: Session, save_id: int, save: schemas.UserGameSaveCreate) -> Optional[models.UserGameSave]:
        db_save = self.get_user_game_save(db, save_id)
        if db_save:
            update_data = save.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_save, field, value)
            db.commit()
            db.refresh(db_save)
        return db_save

    def delete_user_game_save(self, db: Session, save_id: int) -> Optional[models.UserGameSave]:
        db_save = self.get_user_game_save(db, save_id)
        if db_save:
            db.delete(db_save)
            db.commit()
        return db_save

game = GameCRUD()
