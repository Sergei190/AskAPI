import pytest
from app.models.question_answer import Answer

def test_add_answer_to_question(client, db_session):
    # Сначала создаем вопрос
    question_resp = client.post("/questions/", json={"text": "Parent question for answer"})
    assert question_resp.status_code == 200
    question_id = question_resp.json()["id"]

    # Добавляем ответ к вопросу
    response = client.post(
        f"/questions/{question_id}/answers/",
        json={"user_id": "user456", "text": "This is an answer to the parent question"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "This is an answer to the parent question"
    assert data["user_id"] == "user456"
    assert data["question_id"] == question_id
    assert "id" in data
    assert "created_at" in data

    # Проверим, что ответ действительно добавлен в БД (опционально)
    db_answer = db_session.query(Answer).filter(Answer.text == "This is an answer to the parent question").first()
    assert db_answer is not None
    assert db_answer.question_id == question_id


def test_get_answer(client, db_session):
    # Создаем вопрос
    question_resp = client.post("/questions/", json={"text": "Question for answer get"})
    assert question_resp.status_code == 200
    question_id = question_resp.json()["id"]

    # Добавляем ответ
    answer_resp = client.post(f"/questions/{question_id}/answers/", json={"user_id": "user789", "text": "Answer to get"})
    assert answer_resp.status_code == 200
    answer_id = answer_resp.json()["id"]

    # Получаем ответ
    response = client.get(f"/answers/{answer_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == answer_id
    assert data["text"] == "Answer to get"
    assert data["user_id"] == "user789"
    assert data["question_id"] == question_id


def test_delete_answer(client, db_session):
    # Создаем вопрос
    question_resp = client.post("/questions/", json={"text": "Question for answer delete"})
    assert question_resp.status_code == 200
    question_id = question_resp.json()["id"]

    # Добавляем ответ
    answer_resp = client.post(f"/questions/{question_id}/answers/", json={"user_id": "user000", "text": "Answer to delete"})
    assert answer_resp.status_code == 200
    answer_id = answer_resp.json()["id"]

    # Удаляем ответ
    response = client.delete(f"/answers/{answer_id}")
    assert response.status_code == 200
    assert response.json()["message"] == f"Answer with id {answer_id} deleted successfully"

    # Проверяем, что ответ больше не существует
    get_resp = client.get(f"/answers/{answer_id}")
    assert get_resp.status_code == 404