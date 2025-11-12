from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import List
from app.schemas.answer import AnswerResponse

class QuestionBase(BaseModel):
    """
    Базовая Pydantic-схема для вопроса.

    Содержит поля, общие для создания и ответа от API.
    Включает валидацию на минимальную длину текста вопроса.
    """
    # Текст вопроса. Не может быть пустым.
    text: str = Field(..., min_length=1, description="Текст вопроса не может быть пустым")


class QuestionCreate(QuestionBase):
    """
    Pydantic-схема для валидации данных при создании нового вопроса.

    Наследует валидацию из QuestionBase. В данном случае не добавляет новых полей.
    """
    pass # Дополнительные поля для создания не требуются, валидация из базового класса


class QuestionResponse(QuestionBase):
    """
    Pydantic-схема для сериализации данных вопроса, возвращаемого API.

    Включает поля, сгенерированные ORM (id, created_at) и вложенный список ответов.
    Настроена на работу с ORM-объектами SQLAlchemy (from_attributes=True).
    """
    # Уникальный идентификатор вопроса, генерируется базой данных.
    id: int
    # Дата и время создания вопроса.
    created_at: datetime
    # Список ответов на этот вопрос. По умолчанию - пустой список.
    answers: List[AnswerResponse] = []

    # Конфигурация модели для работы с ORM-объектами.
    # from_attributes=True позволяет Pydantic извлекать данные из атрибутов ORM-моделей.
    model_config = ConfigDict(from_attributes=True)