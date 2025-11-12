import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import Base, get_db

# Используем in-memory SQLite для тестов (или другую тестовую БД)
# Это изолирует тесты от основной БД
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Зависимость для получения тестовой сессии
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

# Переопределяем зависимость get_db в приложении
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    # Создаем таблицы в тестовой БД
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    # Очищаем таблицы после завершения модуля тестов (опционально)
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def db_session(client): # Используем фикстуру client, чтобы сессия создалась после setup
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()