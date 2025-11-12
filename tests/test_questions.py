import pytest
from app.models.question_answer import Question
from app.schemas.question import QuestionCreate

def test_create_question(client, db_session):
    response = client.post(
        "/questions/",
        json={"text": "Test question for API"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Test question for API"
    assert "id" in data
    assert "created_at" in data

    # Проверим, что вопрос действительно добавлен в БД (опционально)
    db_question = db_session.query(Question).filter(Question.text == "Test question for API").first()
    assert db_question is not None
    assert db_question.text == "Test question for API"


def test_get_questions_list(client, db_session):
    # Сначала создадим несколько вопросов
    client.post("/questions/", json={"text": "First question"})
    client.post("/questions/", json={"text": "Second question"})

    response = client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2  # Может быть больше, если были вопросы от других тестов
    # Проверим, что хотя бы один из созданных вопросов есть в списке
    texts = [q["text"] for q in data]
    assert "First question" in texts
    assert "Second question" in texts


def test_get_question_with_answers(client, db_session):
    # Создаем вопрос
    create_resp = client.post("/questions/", json={"text": "Question with answers"})
    assert create_resp.status_code == 200
    question_id = create_resp.json()["id"]

    # Добавляем ответ к вопросу
    answer_resp = client.post(f"/questions/{question_id}/answers/", json={"user_id": "user123", "text": "An answer"})
    assert answer_resp.status_code == 200

    # Получаем вопрос и проверяем, что ответ есть
    response = client.get(f"/questions/{question_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == question_id
    assert data["text"] == "Question with answers"
    assert len(data["answers"]) == 1
    assert data["answers"][0]["text"] == "An answer"
    assert data["answers"][0]["user_id"] == "user123"


def test_delete_question(client, db_session):
    # Создаем вопрос
    create_resp = client.post("/questions/", json={"text": "Question to delete"})
    assert create_resp.status_code == 200
    question_id = create_resp.json()["id"]

    # Удаляем вопрос
    response = client.delete(f"/questions/{question_id}")
    assert response.status_code == 200
    assert response.json()["message"] == f"Question with id {question_id} and its answers deleted successfully"

    # Проверяем, что вопрос больше не существует
    get_resp = client.get(f"/questions/{question_id}")
    assert get_resp.status_code == 404