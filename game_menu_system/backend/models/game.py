from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base

class GameCategory(Base):
    __tablename__ = "game_categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True, nullable=False)
    description = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    games = relationship("Game", back_populates="category")

class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True, nullable=False)
    description = Column(Text, nullable=True)
    category_id = Column(Integer, ForeignKey("game_categories.id"), nullable=True)
    developer = Column(String(100), nullable=True)
    publisher = Column(String(100), nullable=True)
    release_date = Column(DateTime, nullable=True)
    icon_url = Column(String(255), nullable=True)
    banner_url = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    category = relationship("GameCategory", back_populates="games")
    saves = relationship("UserGameSave", back_populates="game")

class UserGameSave(Base):
    __tablename__ = "user_game_saves"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    game_id = Column(Integer, ForeignKey("games.id"), nullable=False)
    save_data = Column(Text, nullable=False)
    save_name = Column(String(100), nullable=False, default="Auto Save")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", back_populates="game_saves")
    game = relationship("Game", back_populates="saves")
