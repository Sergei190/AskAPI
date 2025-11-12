from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Создаем движок SQLAlchemy, представляющий интерфейс к базе данных.
# URL подключения берется из настроек.
engine = create_engine(
    settings.DATABASE_URL,
    # echo=True # Раскомментируйте, чтобы логгировать SQL-запросы (полезно для отладки)
)

# Создаем локальную сессию SQLAlchemy.
# autocommit=False: транзакции не фиксируются автоматически.
# autoflush=False: изменения не сбрасываются в БД автоматически до commit().
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс для ORM-моделей SQLAlchemy.
# Все модели будут наследоваться от этого класса.
Base = declarative_base()

def get_db():
    """
    Зависимость FastAPI для получения сессии SQLAlchemy.

    Эта функция используется FastAPI для предоставления сессии базы данных
    в эндпоинтах (роутерах). Она гарантирует, что сессия будет закрыта
    после завершения обработки запроса.

    Yields:
        Session: Экземпляр сессии SQLAlchemy.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()