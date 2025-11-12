from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    """
    Класс для загрузки и валидации настроек приложения.

    Загружает переменные окружения (или из .env файла) с помощью Pydantic.
    Использует Field для определения валидации и получения значений из env.
    """
    # URL-адрес для подключения к базе данных.
    # Обязательное поле, значение берется из переменной окружения DATABASE_URL.
    DATABASE_URL: str = Field(...)

    # Конфигурация для Pydantic Settings.
    # Указывает, что переменные окружения загружаются из файла .env,
    # и чувствительны к регистру.
    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


# Экземпляр класса Settings, через который можно получить доступ к настройкам.
settings = Settings()