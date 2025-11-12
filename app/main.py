from fastapi import FastAPI
from app.api import questions
# Импортируем список роутеров из answers
from app.api.answers import router as answers_routers

# Создаем экземпляр FastAPI приложения с заголовком и описанием
app = FastAPI(title="API-сервис для вопросов и ответов", description="Простой API для управления вопросами и ответами.")

# Подключаем роутер для эндпоинтов /questions/
app.include_router(questions.router)

# answers_routers - это список роутеров ([questions_answers_router, answers_router])
# Цикл необходим, чтобы подключить каждый из них к основному приложению
for router in answers_routers:
    app.include_router(router)


# Корневой эндпоинт для проверки состояния приложения
@app.get("/")
def read_root():
    """
    Корневой эндпоинт API.

    Возвращает простое сообщение, подтверждающее, что приложение запущено.

    Returns:
        dict: Словарь с сообщением.
    """
    return {"message": "API-сервис для вопросов и ответов запущен!"}