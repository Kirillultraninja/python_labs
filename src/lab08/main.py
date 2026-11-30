import os
import json
from src.lab08.models import make_student, format_student, update_student
from src.lab08.serialize import students_to_json, students_from_json

def create_test_files():
    """Создает файлы с тестовыми данными, если их нет."""
    os.makedirs("data/lab08", exist_ok=True)

    # Файл с хорошими данными
    good_data = [
        {"fio": "Иванов Иван Иванович", "birthdate": "2007-05-14", "group": "БИВТ-26-6-1", "gpa": 4.3},
        {"fio": "Петрова Анна Сергеевна", "birthdate": "2006-11-02", "group": "БИВТ-26-6-2", "gpa": 4.8}
    ]
    with open("data/lab08/students_input.json", "w", encoding="utf-8") as f:
        json.dump(good_data, f, ensure_ascii=False, indent=2)

    # Файл с битыми данными (для проверки валидации)
    bad_data = [
        {"fio": "Плохая Дата", "birthdate": "2003-02-30", "group": "БИВТ-26-6-1", "gpa": 4.0}, # Несуществующая дата
        {"fio": "Высокий GPA", "birthdate": "2006-12-12", "group": "БИВТ-26-6-3", "gpa": 7.0}, # GPA > 5
        {"fio": "Хороший Студент", "birthdate": "2008-01-01", "group": "БИВТ-26-6-4", "gpa": 5.0} # Валидная запись
    ]
    with open("data/lab08/students_bad.json", "w", encoding="utf-8") as f:
        json.dump(bad_data, f, ensure_ascii=False, indent=2)

def main():
    print("=== 1. Создание и валидация ===")
    s = make_student("Сидоров Алексей Петрович", "2007-01-20", "БИВТ-26-6-1", 3.9)
    print(f"Создан студент: {format_student(s)}")

    print("\n=== 2. Сериализация в JSON ===")
    create_test_files()
    students_to_json([s], "data/lab08/students_output.json")
    print("Файл data/lab08/students_output.json успешно создан и записан.")

    print("\n=== 3. Десериализация (хорошие данные) ===")
    loaded = students_from_json("data/lab08/students_output.json")
    print(f"Загружено записей: {len(loaded)}")
    print(f"ФИО загруженного: {loaded[0]['fio']}")

    print("\n=== 4. Обработка битых данных (политика skip) ===")
    print("Пытаемся прочитать students_bad.json...")
    good_students = students_from_json("data/lab08/students_bad.json")
    print(f"Итог: загружено {len(good_students)} корректных записей.")

    print("\n=== 5. Доп. задание: Обновление записи (update_student) ===")
    print(f"До обновления:   {format_student(s)}")
    s_updated = update_student(s, gpa=5.0, group="БИВТ-26-6-5")
    print(f"После обновления: {format_student(s_updated)}")

if __name__ == "__main__":
    main()