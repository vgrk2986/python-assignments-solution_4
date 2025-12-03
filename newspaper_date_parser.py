
from datetime import datetime

def parse_newspaper_date():
    """
    Парсит дату из газеты в формат datetime на основе введенных данных
    """
    print("=" * 50)
    print("ПАРСЕР ДАТ ИЗ ГАЗЕТ")
    print("=" * 50)
    print("
Доступные газеты:")
    print("1. The Moscow Times (формат: Wednesday, October 2, 2002)")
    print("2. The Guardian (формат: Friday, 11.10.13)")
    print("3. Daily News (формат: Thursday, 18 August 1977)")
    print("-" * 50)
    
    # Словарь с форматами для каждой газеты
    formats = {
        "The Moscow Times": "%A, %B %d, %Y",      # Wednesday, October 2, 2002
        "The Guardian": "%A, %d.%m.%y",           # Friday, 11.10.13
        "Daily News": "%A, %d %B %Y"              # Thursday, 18 August 1977
    }
    
    # Примеры дат для подсказки
    examples = {
        "The Moscow Times": "Например: Wednesday, October 2, 2002",
        "The Guardian": "Например: Friday, 11.10.13",
        "Daily News": "Например: Thursday, 18 August 1977"
    }
    
    while True:
        try:
            # Ввод названия газеты
            print("
Введите название газеты (или 'q' для выхода):")
            newspaper = input("> ").strip()
            
            if newspaper.lower() == 'q':
                print("Выход из программы...")
                break
            
            # Проверяем, поддерживается ли газета
            if newspaper not in formats:
                print(f"⚠️  Ошибка: Газета '{newspaper}' не поддерживается.")
                print(f"Поддерживаемые газеты: {', '.join(formats.keys())}")
                continue
            
            # Показываем пример формата
            print(f"
Формат даты для {newspaper}: {examples[newspaper]}")
            
            # Ввод даты
            print("Введите дату в указанном формате:")
            date_str = input("> ").strip()
            
            # Парсим дату
            format_str = formats[newspaper]
            date_obj = datetime.strptime(date_str, format_str)
            
            # Выводим результат
            print("
" + "=" * 50)
            print("РЕЗУЛЬТАТ:")
            print(f"Газета: {newspaper}")
            print(f"Введенная дата: {date_str}")
            print(f"Объект datetime: {date_obj}")
            print(f"Дата (только дата): {date_obj.date()}")
            print(f"Год: {date_obj.year}")
            print(f"Месяц: {date_obj.month}")
            print(f"День: {date_obj.day}")
            print(f"День недели: {date_obj.strftime('%A')}")
            print("=" * 50)
            
            # Спросим, хотим ли продолжить
            print("
Хотите ввести еще одну дату? (y/n)")
            choice = input("> ").strip().lower()
            if choice != 'y':
                print("Выход из программы...")
                break
                
        except ValueError as e:
            print(f"
❌ Ошибка парсинга: {e}")
            print("Проверьте формат даты и попробуйте снова.")
        except Exception as e:
            print(f"
❌ Неожиданная ошибка: {e}")

# Запускаем программу
if __name__ == "__main__":
    parse_newspaper_date()
    