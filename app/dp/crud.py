from sqlalchemy.orm import Session
from app.models.question_answer import Question, Answer
from app.schemas.question import QuestionCreate
from app.schemas.answer import AnswerCreate

def create_question(db: Session, question: QuestionCreate) -> Question:
    """
    Создает новый вопрос в базе данных.

    Args:
        db: Сессия SQLAlchemy.
        question: Pydantic-схема с данными для создания вопроса.

    Returns:
        Созданный объект Question.
    """
    db_question = Question(text=question.text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question


def get_question(db: Session, question_id: int) -> Question | None:
    """
    Получает вопрос по его ID.

    Args:
        db: Сессия SQLAlchemy.
        question_id: ID вопроса.

    Returns:
        Объект Question или None, если вопрос не найден.
    """
    return db.query(Question).filter(Question.id == question_id).first()


def get_questions(db: Session, skip: int = 0, limit: int = 100) -> list[Question]:
    """
    Получает список вопросов.

    Args:
        db: Сессия SQLAlchemy.
        skip: Количество вопросов для пропуска (для пагинации).
        limit: Максимальное количество возвращаемых вопросов (для пагинации).

    Returns:
        Список объектов Question.
    """
    return db.query(Question).offset(skip).limit(limit).all()


def delete_question(db: Session, question_id: int) -> bool:
    """
    Удаляет вопрос по его ID.

    Args:
        db: Сессия SQLAlchemy.
        question_id: ID вопроса для удаления.

    Returns:
        True, если вопрос был удален, False, если не найден.
    """
    db_question = db.query(Question).filter(Question.id == question_id).first()
    if db_question:
        db.delete(db_question)
        # Каскадное удаление ответов произойдет автоматически благодаря
        # настройке cascade="all, delete-orphan" в модели Question
        db.commit()
        return True
    return False


# --- CRUD операции для Answer ---

def create_answer(db: Session, answer: AnswerCreate, question_id: int) -> Answer:
    """
    Создает новый ответ к указанному вопросу.

    Args:
        db: Сессия SQLAlchemy.
        answer: Pydantic-схема с данными для создания ответа.
        question_id: ID вопроса, к которому добавляется ответ.

    Returns:
        Созданный объект Answer.
    """
    db_answer = Answer(text=answer.text, user_id=answer.user_id, question_id=question_id)
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def get_answer(db: Session, answer_id: int) -> Answer | None:
    """
    Получает ответ по его ID.

    Args:
        db: Сессия SQLAlchemy.
        answer_id: ID ответа.

    Returns:
        Объект Answer или None, если ответ не найден.
    """
    return db.query(Answer).filter(Answer.id == answer_id).first()


def delete_answer(db: Session, answer_id: int) -> bool:
    """
    Удаляет ответ по его ID.

    Args:
        db: Сессия SQLAlchemy.
        answer_id: ID ответа для удаления.

    Returns:
        True, если ответ был удален, False, если не найден.
    """
    db_answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if db_answer:
        db.delete(db_answer)
        db.commit()
        return True
    return False

# Функция для получения всех ответов к конкретному вопросу
def get_answers_by_question_id(db: Session, question_id: int, skip: int = 0, limit: int = 100) -> list[Answer]:
    """
    Получает список ответов для указанного вопроса.

    Args:
        db: Сессия SQLAlchemy.
        question_id: ID вопроса.
        skip: Количество ответов для пропуска (для пагинации).
        limit: Максимальное количество возвращаемых ответов (для пагинации).

    Returns:
        Список объектов Answer.
    """
    return db.query(Answer).filter(Answer.question_id == question_id).offset(skip).limit(limit).all()