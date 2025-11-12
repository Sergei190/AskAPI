from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class AnswerBase(BaseModel):
    """
    Базовая Pydantic-схема для ответа.

    Содержит поля, общие для создания и ответа от API.
    Включает валидацию на минимальную длину строк.
    """
    # Идентификатор пользователя, оставившего ответ. Не может быть пустым.
    user_id: str = Field(..., min_length=1, description="user_id не может быть пустым")
    # Текст ответа. Не может быть пустым.
    text: str = Field(..., min_length=1, description="Текст ответа не может быть пустым")


class AnswerCreate(AnswerBase):
    """
    Pydantic-схема для валидации данных при создании нового ответа.

    Наследует валидацию из AnswerBase. В данном случае не добавляет новых полей.
    """
    pass # Дополнительные поля для создания не требуются, валидация из базового класса


class AnswerResponse(AnswerBase):
    """
    Pydantic-схема для сериализации данных ответа, возвращаемого API.

    Включает поля, сгенерированные ORM (id, question_id, created_at).
    Настроена на работу с ORM-объектами SQLAlchemy (from_attributes=True).
    """
    # Уникальный идентификатор ответа, генерируется базой данных.
    id: int
    # Идентификатор вопроса, к которому относится ответ.
    question_id: int
    # Дата и время создания ответа.
    created_at: datetime

    # Конфигурация модели для работы с ORM-объектами.
    # from_attributes=True позволяет Pydantic извлекать данные из атрибутов ORM-моделей.
    model_config = ConfigDict(from_attributes=True)