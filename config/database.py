import os
from pathlib import Path
from dotenv import load_dotenv

# Определяем путь к .env файлу
BASE_DIR = Path(__file__).resolve().parent.parent  # Поднимаемся на уровень выше из config/
ENV_PATH = BASE_DIR / '.env'

print(f"🔍 Загрузка .env из: {ENV_PATH}")
print(f"🔍 Файл .env существует: {ENV_PATH.exists()}")

# Загружаем переменные окружения
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)
    print("✅ .env загружен")
else:
    print("⚠️  Файл .env не найден, использую переменные окружения системы")

# Получаем значения из переменных окружения
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'postgres')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'

print(f"📊 Загруженные параметры:")
print(f"  DB_HOST: {DB_HOST}")
print(f"  DB_PORT: {DB_PORT}")
print(f"  DB_NAME: {DB_NAME}")
print(f"  DB_USER: {DB_USER}")
print(f"  DB_PASSWORD: {'***' if DB_PASSWORD else '(пусто)'}")


class DatabaseConfig:
    """Конфигурация подключения к PostgreSQL"""

    # Экспортируем переменные как атрибуты класса
    DB_HOST = DB_HOST
    DB_PORT = DB_PORT
    DB_NAME = DB_NAME
    DB_USER = DB_USER
    DB_PASSWORD = DB_PASSWORD

    @staticmethod
    def get_dsn():
        """Получение строки подключения DSN"""
        # Используем переменные напрямую
        password = DB_PASSWORD
        if not password:
            print("⚠️  ВНИМАНИЕ: Пароль БД не указан!")

        dsn = (
            f"postgresql://{DB_USER}:"
            f"{password}@"
            f"{DB_HOST}:"
            f"{DB_PORT}/"
            f"{DB_NAME}"
        )

        # Маскируем пароль для вывода
        masked_dsn = dsn.replace(password, '***') if password else dsn
        print(f"🔧 Сгенерирован DSN: {masked_dsn}")
        return dsn

    @staticmethod
    def get_engine_kwargs():
        """Дополнительные параметры для движка SQLAlchemy"""
        return {
            'echo': DEBUG,  # Показывать SQL запросы
            'pool_size': 5,
            'max_overflow': 10,
            'pool_timeout': 30
        }