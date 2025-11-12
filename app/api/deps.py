from typing import Generator
from sqlalchemy.orm import Session
from app.core.database import get_db


def get_db_session() -> Generator[Session, None, None]:
    """
    Зависимость FastAPI для получения сессии SQLAlchemy.

    Использует генератор из app.core.database.get_db.
    FastAPI автоматически вызывает эту зависимость при необходимости,
    открывает сессию, передает её в эндпоинт и затем закрывает сессию
    после завершения обработки запроса.

    Yields:
        Сессия SQLAlchemy.
    """
    db = next(get_db())
    try:
        yield db
    finally:
        db.close()