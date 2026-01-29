import os
import sys

# Добавляем путь для импортов
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

print(f"📁 Рабочая директория: {current_dir}")

# Импортируем необходимые модули
try:
    from db.session import init_db, get_db, close_db
    from models.models import create_tables, Publisher, Book, Shop, Stock, Sale

    print("✅ Все модули успешно импортированы")
except ImportError as e:
    print(f"❌ Ошибка импорта: {e}")
    sys.exit(1)


def main():
    """Основная функция приложения"""
    print("\n" + "=" * 50)
    print("🚀 ЗАПУСК ПРИЛОЖЕНИЯ ДЛЯ РАБОТЫ С БАЗОЙ ДАННЫХ")
    print("=" * 50)

    try:
        # 1. Инициализация подключения к БД
        print("\n1. 📡 ИНИЦИАЛИЗАЦИЯ ПОДКЛЮЧЕНИЯ К БАЗЕ ДАННЫХ")
        if not init_db():
            print("❌ Не удалось подключиться к базе данных")
            return

        # 2. Создание таблиц
        print("\n2. 🏗️  СОЗДАНИЕ ТАБЛИЦ В БАЗЕ ДАННЫХ")
        try:
            create_tables()
            print("✅ Таблицы успешно созданы")
        except Exception as e:
            print(f"❌ Ошибка при создании таблиц: {e}")
            return

        # 3. Добавление тестовых данных (ИСПРАВЛЕННЫЙ ВАРИАНТ)
        print("\n3. 📝 ДОБАВЛЕНИЕ ТЕСТОВЫХ ДАННЫХ")
        try:
            with get_db() as session:
                print("   Создание издателя...")
                publisher = Publisher(name="Эксмо")
                session.add(publisher)
                session.flush()  # Получаем ID без коммита
                print(f"   ✅ Издатель создан: {publisher.name} (ID: {publisher.id})")

                print("   Создание книг...")
                # ИСПРАВЛЕНО: используем правильные имена полей
                books = [
                    Book(title="Python для начинающих", publisher_id=publisher.id),
                    Book(title="Продвинутый Python", publisher_id=publisher.id),
                    Book(title="SQLAlchemy в действии", publisher_id=publisher.id),
                ]
                session.add_all(books)
                print(f"   ✅ Книги созданы: {len(books)} шт.")

                print("   Создание магазина...")
                shop = Shop(name="Буквоед")
                session.add(shop)
                session.flush()
                print(f"   ✅ Магазин создан: {shop.name} (ID: {shop.id})")

                print("   Создание записи на складе...")
                stock = Stock(book_id=books[0].id, shop_id=shop.id, count=10)
                session.add(stock)
                print(f"   ✅ Запись на складе создана: {stock.count} шт. книги ID {stock.book_id}")

                # Контекстный менеджер автоматически сделает commit
                print("   💾 Сохранение данных в БД...")

            print("✅ Все тестовые данные успешно добавлены")

        except Exception as e:
            print(f"❌ Ошибка при добавлении данных: {e}")
            import traceback
            traceback.print_exc()
            return

        # 4. Чтение и проверка данных
        print("\n4. 📖 ЧТЕНИЕ И ПРОВЕРКА ДАННЫХ ИЗ БАЗЫ")
        try:
            with get_db() as session:
                print("   Получение списка издателей...")
                publishers = session.query(Publisher).all()
                print(f"   ✅ Найдено издателей: {len(publishers)}")

                if publishers:
                    for pub in publishers:
                        print(f"\n   📚 Издатель: {pub.name} (ID: {pub.id})")

                        # Получаем книги этого издателя через relationship
                        books = session.query(Book).filter(Book.publisher_id == pub.id).all()
                        print(f"      Книги ({len(books)}):")
                        for book in books:
                            print(f"        • {book.title} (ID: {book.id})")

                print("\n   Получение списка магазинов...")
                shops = session.query(Shop).all()
                print(f"   ✅ Найдено магазинов: {len(shops)}")

                print("\n   Получение общего количества записей...")
                total_books = session.query(Book).count()
                total_shops = session.query(Shop).count()
                total_stock = session.query(Stock).count()

                print(f"\n   📊 ИТОГОВАЯ СТАТИСТИКА:")
                print(f"      • Издателей: {len(publishers)}")
                print(f"      • Книг: {total_books}")
                print(f"      • Магазинов: {total_shops}")
                print(f"      • Записей на складе: {total_stock}")

        except Exception as e:
            print(f"❌ Ошибка при чтении данных: {e}")

        # 5. Завершение работы
        print("\n5. 🔚 ЗАВЕРШЕНИЕ РАБОТЫ")
        close_db()

    except Exception as e:
        print(f"\n❌ КРИТИЧЕСКАЯ ОШИБКА: {e}")
        import traceback
        traceback.print_exc()

    print("\n" + "=" * 50)
    print("🏁 РАБОТА ПРИЛОЖЕНИЯ ЗАВЕРШЕНА")
    print("=" * 50)


if __name__ == "__main__":
    main()



