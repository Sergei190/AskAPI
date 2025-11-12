from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.dp import crud
from app.schemas.question import QuestionCreate, QuestionResponse
from app.schemas.answer import AnswerResponse
from app.api.deps import get_db
from typing import List

# Роутер для эндпоинтов, связанных с вопросами
router = APIRouter(prefix="/questions", tags=["questions"])

@router.get("/", response_model=list[QuestionResponse])
def get_questions_list(
        skip: int = 0,
        limit: int = 100,
        db: Session = Depends(get_db)
):
    """
    Получает список вопросов.

    Args:
        skip (int, optional): Количество вопросов для пропуска (для пагинации). По умолчанию 0.
        limit (int, optional): Максимальное количество возвращаемых вопросов (для пагинации). По умолчанию 100.
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Returns:
        List[QuestionResponse]: Список объектов вопросов.
    """
    questions = crud.get_questions(db=db, skip=skip, limit=limit)
    return questions

@router.post("/", response_model=QuestionResponse)
def create_question(
        question: QuestionCreate,
        db: Session = Depends(get_db)
):
    """
    Создает новый вопрос.

    Args:
        question (QuestionCreate): Данные для создания вопроса (text).
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Returns:
        QuestionResponse: Данные созданного вопроса.
    """
    db_question = crud.create_question(db=db, question=question)
    return db_question

@router.get("/{question_id}", response_model=QuestionResponse)
def get_question_with_answers(
        question_id: int,
        db: Session = Depends(get_db)
):
    """
    Получает вопрос по ID и все ответы на него.

    Args:
        question_id (int): Уникальный идентификатор вопроса.
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Raises:
        HTTPException: 404, если вопрос с указанным ID не найден.

    Returns:
        QuestionResponse: Данные вопроса и список ответов.
    """
    db_question = crud.get_question(db=db, question_id=question_id)
    if not db_question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return db_question

@router.delete("/{question_id}")
def delete_question(
        question_id: int,
        db: Session = Depends(get_db)
):
    """
    Удаляет вопрос по ID (и все его ответы каскадно).

    Args:
        question_id (int): Уникальный идентификатор вопроса.
        db (Session): Сессия SQLAlchemy, внедренная через зависимость.

    Raises:
        HTTPException: 404, если вопрос с указанным ID не найден.

    Returns:
        dict: Сообщение об успешном удалении.
    """
    success = crud.delete_question(db=db, question_id=question_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return {"message": f"Question with id {question_id} and its answers deleted successfully"}