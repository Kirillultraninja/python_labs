# Отчет по лабораторной работе №8

## Модель данных `Student`

```json
{
  "fio": "Иванов Иван Иванович",
  "birthdate": "2007-05-14",
  "group": "БИВТ-26-6-1",
  "gpa": 4.3
}
```

Список обязательных полей:

```python
STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")
```

### Создание и проверка записи

Функция `make_student(fio, birthdate, group, gpa)` создаёт новую запись, приводит средний балл к `float` и запускает валидацию.

Функция `validate_student(rec)` проверяет:

- передан словарь;
- набор ключей в точности совпадает с `STUDENT_FIELDS`;
- `fio` и `group` являются непустыми строками;
- дата имеет формат `YYYY-MM-DD`, существует и не находится в будущем;
- `gpa` является числом (не `bool`) и находится в диапазоне от `0` до `5`.

Пример создания записи:

```python
from src.lab08.models import make_student

student = make_student(
    "Иванов Иван Иванович",
    "2007-05-14",
    "БИВТ-26-6-1",
    4.3,
)
print(student)
```

Результат:

```python
{'fio': 'Иванов Иван Иванович', 'birthdate': '2007-05-14', 'group': 'БИВТ-26-6-1', 'gpa': 4.3}
```

## Функции модели

- `make_student(...)` — создаёт и валидирует запись студента;
- `validate_student(rec)` — проверяет структуру и значения готовой записи;
- `student_age(rec, today=None)` — вычисляет полное количество лет;
- `format_student(rec)` — формирует строку с ФИО, группой, возрастом и GPA;
- `student_to_dict(rec)` — возвращает валидированную копию записи;
- `student_from_dict(d)` — десериализует словарь, берёт обязательные поля, приводит `gpa` к `float` и валидирует результат;
- `update_student(rec, **fields)` — дополнительная функция, возвращающая новую запись с изменёнными полями, не изменяя исходный словарь;
- `students_from_csv(path)` — дополнительная функция, читает CSV-файл, преобразует `gpa` из строки в число и валидирует каждую запись.

Пример форматирования:

```python
from src.lab08.models import format_student

print(format_student(student))
```

Пример результата:

```text
Иванов И.И. (БИВТ-26-6-1), 18 лет, GPA 4.30
```

Возраст можно вычислить на определённую дату:

```python
from src.lab08.models import student_age

print(student_age(student, "2026-05-13"))
```

Функция `update_student` не меняет исходную запись:

```python
from src.lab08.models import update_student

updated = update_student(student, gpa=4.8)
print(student["gpa"])  # 4.3
print(updated["gpa"])  # 4.8
```

Неизвестное поле вызывает `KeyError`, а неверное новое значение — `ValueError`.

## Сериализация JSON

### Запись JSON

`students_to_json(students, path)` принимает список записей, валидирует каждую и сохраняет массив объектов в JSON. Используются кодировка UTF-8, `ensure_ascii=False` и отступ в два пробела.

```python
from src.lab08.models import make_student
from src.lab08.serialize import students_to_json

students = [
    make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3),
    make_student("Петрова Анна Сергеевна", "2006-11-02", "БИВТ-26-6-1", 4.8),
]

students_to_json(students, r"data\lab08\students_output.json")
```

JSON до преобразования записи в Python:

```json
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  }
]
```

JSON после чтения и десериализации снова превращается в список словарей `Student` с теми же четырьмя полями.

### Чтение JSON

`students_from_json(path, policy="skip")` читает JSON, проверяет, что корневой объект является списком, а затем пропускает каждую запись через `student_from_dict`.

```python
from src.lab08.serialize import students_from_json

students = students_from_json(r"data\lab08\students_input.json")
for item in students:
    print(item)
```

Для JSON используется политика `skip`: если запись некорректна, программа выводит сообщение с номером записи и причиной, пропускает её и продолжает работу. В конце выводится количество пропущенных записей.

Пример вывода при чтении файла с битыми данными:

```text
Skipping record 0: invalid birthdate: day is out of range for month
Skipping record 1: gpa must be between 0 and 5
Skipped 2 invalid record(s)
```

Отсутствующий файл вызывает `FileNotFoundError`, а JSON, корнем которого является не список, — `ValueError`.

## Дополнительное чтение CSV

`students_from_csv(path)` ожидает CSV с заголовком:

```csv
fio,birthdate,group,gpa
```

`csv.DictReader` читает все значения как строки, поэтому поле `gpa` отдельно преобразуется в `float` до вызова `student_from_dict`. После этого запись проходит обычную валидацию модели.

Политика обработки — `strict`: неверный заголовок, лишний столбец, нечисловой GPA или другая ошибка строки прекращают чтение и вызывают `ValueError` с номером строки.

## Демонстрация работы

Файл `main.py` содержит полный сценарий использования всех функций: создание записи, сериализация, десериализация, обработка битых данных (политика `skip`) и обновление записи (`update_student`).

Запуск из корня проекта:

```bash
python -m src.lab08.main
```

Ожидаемый вывод в консоль:

```text
=== 1. Создание и валидация ===
Создан студент: Сидоров А.П. (БИВТ-26-6-1), 19 лет, GPA 3.90

=== 2. Сериализация в JSON ===
Файл data/lab08/students_output.json успешно создан и записан.

=== 3. Десериализация (хорошие данные) ===
Загружено записей: 1
ФИО загруженного: Сидоров Алексей Петрович

=== 4. Обработка битых данных (политика skip) ===
Пытаемся прочитать students_bad.json...
Skipping record 0: invalid birthdate: day is out of range for month
Skipping record 1: gpa must be between 0 and 5
Skipped 2 invalid record(s)
Итог: загружено 1 корректных записей.

=== 5. Доп. задание: Обновление записи (update_student) ===
До обновления:   Сидоров А.П. (БИВТ-26-6-1), 19 лет, GPA 3.90
После обновления: Сидоров А.П. (БИВТ-26-6-5), 19 лет, GPA 5.00
```