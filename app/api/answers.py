from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dp import crud
from app.schemas.answer import AnswerCreate, AnswerResponse
from app.api.deps import get_db
from app.models.question_answer import Question

# Роутер для эндпоинтов вида /questions/{id}/answers/
# У него нет общего префикса, чтобы путь был точным
questions_answers_router = APIRouter(tags=["answers_to_questions"])

# Роутер для эндпоинтов вида /answers/{id}
# У него есть префикс /answers
answers_router = APIRouter(prefix="/answers", tags=["answers"])


@questions_answers_router.post("/questions/{question_id}/answers/", response_model=AnswerResponse)
def add_answer_to_question(
    question_id: int,
    answer: AnswerCreate,
    db: Session = Depends(get_db)
):
    """
    Добавляет новый ответ к вопросу с указанным ID.

    Args:
        question_id (int): Уникальный идентификатор вопроса.
        answer (AnswerCreate): Данные для создания ответа (user_id, text).
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Raises:
        HTTPException: 404, если вопрос с указанным ID не найден.

    Returns:
        AnswerResponse: Данные созданного ответа.
    """
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )

    db_answer = crud.create_answer(db=db, answer=answer, question_id=question_id)
    return db_answer


@answers_router.get("/{answer_id}", response_model=AnswerResponse)
def get_answer(
    answer_id: int,
    db: Session = Depends(get_db)
):
    """
    Получает ответ с указанным ID.

    Args:
        answer_id (int): Уникальный идентификатор ответа.
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Raises:
        HTTPException: 404, если ответ с указанным ID не найден.

    Returns:
        AnswerResponse: Данные ответа.
    """
    db_answer = crud.get_answer(db=db, answer_id=answer_id)
    if not db_answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Answer with id {answer_id} not found"
        )
    return db_answer


@answers_router.delete("/{answer_id}")
def delete_answer(
    answer_id: int,
    db: Session = Depends(get_db)
):
    """
    Удаляет ответ с указанным ID.

    Args:
        answer_id (int): Уникальный идентификатор ответа.
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Raises:
        HTTPException: 404, если ответ с указанным ID не найден.

    Returns:
        dict: Сообщение об успешном удалении.
    """
    success = crud.delete_answer(db=db, answer_id=answer_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Answer with id {answer_id} not found"
        )
    return {"message": f"Answer with id {answer_id} deleted successfully"}

# Экспортируем оба роутера
router = [questions_answers_router, answers_router]