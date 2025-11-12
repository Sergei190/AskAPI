from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class Question(Base):
    """
    ORM-модель для представления вопроса в базе данных.

    Attributes:
        id (int): Уникальный идентификатор вопроса, автоинкремент.
        text (str): Текст вопроса. Не может быть пустым.
        created_at (datetime): Дата и время создания вопроса. Устанавливается автоматически.
        answers (List[Answer]): Список ответов, связанных с этим вопросом.
                                Обеспечивает каскадное удаление связанных ответов.
    """
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String, nullable=False)  # Текст вопроса не может быть пустым
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Связь "один ко многим" с Answer: один вопрос может иметь много ответов
    # cascade="all, delete-orphan" обеспечивает каскадное удаление связанных ответов
    answers = relationship("Answer", back_populates="question", cascade="all, delete-orphan")


class Answer(Base):
    """
    ORM-модель для представления ответа на вопрос в базе данных.

    Attributes:
        id (int): Уникальный идентификатор ответа, автоинкремент.
        question_id (int): Внешний ключ, ссылающийся на id вопроса (Question.id). Не может быть пустым.
        user_id (str): Идентификатор пользователя, оставившего ответ. Не может быть пустым.
        text (str): Текст ответа. Не может быть пустым.
        created_at (datetime): Дата и время создания ответа. Устанавливается автоматически.
        question (Question): Объект вопроса, к которому относится этот ответ.
    """
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    user_id = Column(String, nullable=False)  # Идентификатор пользователя
    text = Column(String, nullable=False)  # Текст ответа не может быть пустым
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Связь "многие к одному" с Question
    question = relationship("Question", back_populates="answers")