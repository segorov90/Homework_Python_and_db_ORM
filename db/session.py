import sys
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager

# Добавляем путь для импорта config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Импортируем напрямую из config.database
try:
    from config.database import DatabaseConfig

    print("✅ Конфигурация БД успешно загружена")
except ImportError as e:
    print(f"❌ Ошибка импорта DatabaseConfig: {e}")
    print(f"   Текущий путь: {os.path.dirname(os.path.abspath(__file__))}")
    raise

# Глобальные переменные для движка и сессии
_engine = None
_SessionLocal = None
_is_initialized = False


def init_db(force=False):
    """Инициализация подключения к базе данных"""
    global _engine, _SessionLocal, _is_initialized

    if _is_initialized and not force:
        print("✅ Подключение уже инициализировано")
        return True

    try:
        print("🔧 Инициализация подключения к БД...")

        # Получаем параметры подключения
        dsn = DatabaseConfig.get_dsn()

        # Параметры движка
        engine_kwargs = DatabaseConfig.get_engine_kwargs()

        # Создаем движок
        _engine = create_engine(dsn, **engine_kwargs)

        # Проверяем подключение (ВАЖНО: используем text() для SQL запросов)
        with _engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print(f"   Проверка подключения: {result.scalar()}")

        # Создаем фабрику сессий
        _SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=_engine
        )

        _is_initialized = True
        print(f"✅ Подключение к БД успешно установлено")
        return True

    except Exception as e:
        print(f"❌ Ошибка инициализации БД: {e}")
        import traceback
        traceback.print_exc()

        # Сбрасываем состояние при ошибке
        _engine = None
        _SessionLocal = None
        _is_initialized = False
        return False


def get_session():
    """Получение сессии БД"""
    global _SessionLocal

    # Если сессия не инициализирована, инициализируем
    if _SessionLocal is None:
        print("⚠️  Сессия не инициализирована, инициализируем...")
        if not init_db():
            raise RuntimeError("Не удалось инициализировать подключение к БД")

    # Создаем и возвращаем сессию
    try:
        return _SessionLocal()
    except Exception as e:
        print(f"❌ Ошибка создания сессии: {e}")
        raise


@contextmanager
def get_db():
    """Контекстный менеджер для работы с сессиями БД"""
    session = get_session()
    try:
        print("📝 Начало работы с сессией БД")
        yield session
        session.commit()
        print("✅ Изменения успешно сохранены в БД")
    except Exception as e:
        session.rollback()
        print(f"❌ Ошибка в сессии: {e}")
        raise
    finally:
        session.close()
        print("🔒 Сессия закрыта")


def get_engine():
    """Получение движка БД"""
    global _engine
    if _engine is None:
        init_db()
    return _engine


def close_db():
    """Закрытие всех подключений"""
    global _engine, _SessionLocal, _is_initialized

    if _engine:
        _engine.dispose()
        print("✅ Все соединения с БД закрыты")

    _engine = None
    _SessionLocal = None
    _is_initialized = False