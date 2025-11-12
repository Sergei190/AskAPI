# alembic/env.py

"""
Скрипт конфигурации Alembic для миграций базы данных.

Этот файл настраивает Alembic для подключения к базе данных
и получения метаданных ORM моделей вашего приложения FastAPI
для автоматической генерации миграций (autogenerate).
"""

from logging.config import fileConfig
import os
import sys
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# Добавляем корень проекта в sys.path
# Это позволяет импортировать модули из пакета app
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.core.config import Settings
from app.models.question_answer import Base  # Явно импортируем Base из модели

# Загружаем настройки (включая DATABASE_URL)
settings = Settings()

# Получаем объект конфигурации Alembic из alembic.ini
config = context.config

# Настройка логирования из файла конфигурации (если указан)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Указываем метаданные, которые Alembic будет использовать для autogenerate
target_metadata = Base.metadata

# Передаем URL базы данных в конфигурацию Alembic
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)


def run_migrations_offline() -> None:
    """
    Запуск миграций в 'офлайн' режиме.

    В этом режиме не создается подключение к БД.
    Alembic получает URL базы данных из конфигурации
    и генерирует SQL-скрипты, которые можно выполнить позже вручную.
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Запуск миграций в 'онлайн' режиме.

    В этом режиме создается подключение к БД,
    и миграции применяются напрямую к базе данных.
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


# Определяем, в каком режиме запускать миграции
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()