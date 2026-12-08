# Отчет по лабораторной работе №9

## CSV-хранилище студентов

В `group.py` реализованы функции для создания и чтения CSV-хранилища, добавления, вывода, поиска, обновления и удаления студентов. Записи валидируются по модели `Student` из ЛР8; повторное ФИО добавить нельзя. В `cli_students.py` доступны команды `add`, `list`, `find`, `update`, `remove` и `stats`.

## Проверка работы

Команды запускались из корня репозитория. Хранилище: `data/lab09/students.csv`.

### Добавление студентов

```powershell
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate "2007-10-10" --group "БИВТ-26-6-1" --gpa 4.3
python -m src.lab09.cli_students add --fio "Петрова Анна Сергеевна" --birthdate "2006-12-01" --group "БИВТ-26-6-1" --gpa 4.9
python -m src.lab09.cli_students add --fio "Сидоров Дмитрий Олегович" --birthdate "2008-03-22" --group "БИВТ-26-6-2" --gpa 3.8
python -m src.lab09.cli_students add --fio "Козлова Мария Андреевна" --birthdate "2007-05-14" --group "БИВТ-26-6-2" --gpa 4.5
```

![Добавление студентов](../../images/lab09/add_stud.png)

### Список и сортировка

Проверен вывод списка без сортировки и сортировка по GPA и ФИО.

```powershell
python -m src.lab09.cli_students list
python -m src.lab09.cli_students list --sort gpa
python -m src.lab09.cli_students list --sort fio
```
Без сортировки:

![Список студентов и сортировка](../../images/lab09/list_nosort.png)

С сортировкой

![Список студентов и сортировка](../../images/lab09/vivod_sort.png)

### Поиск, обновление, удаление и статистика

```powershell
python -m src.lab09.cli_students find --q "иван"
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.7
python -m src.lab09.cli_students remove --fio "Сидоров Дмитрий Олегович"
python -m src.lab09.cli_students stats
python -m src.lab09.cli_students list
```

![Поиск, обновление, удаление и статистика](../../images/lab09/crud.png)

---

## Обработка ошибок и валидация

В процессе работы программы проверены все ключевые сценарии ошибок. Все они корректно перехватываются, выводятся в `sys.stderr` с кодом возврата `1`, не приводя к падению приложения.

### 1. Ошибки валидации данных (GPA и дубликаты)

**GPA вне диапазона (меньше 0 или больше 5):**

```powershell
python -m src.lab09.cli_students add --fio "Ошибкин Ошибка Ошибкович" --birthdate "2007-01-01" --group "БИВТ-26-6-1" --gpa 6.0
```

*Ожидаемый вывод (stderr):*

```text
Ошибка: Некорректный средний балл: 6.0. Ожидается число от 0 до 5.
```

**Добавление студента с существующим ФИО:**

```powershell
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate "2007-10-10" --group "БИВТ-26-6-1" --gpa 4.3
```

*Ожидаемый вывод (stderr):*

```text
Ошибка: Студент с ФИО 'Иванов Иван Иванович' уже существует
```

![Ошибки валидации и дубликат](../../images/lab09/oshibki.png)

### 2. Ошибки аргументов и структуры CSV

**Неизвестное поле при обновлении:**

```powershell
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --age 20
```

*Ожидаемый вывод (stderr):*

```text
Ошибка: Неизвестное поле: age
```

**Обновление без указания полей:**

```powershell
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович"
```

*Ожидаемый вывод (stderr):*

```text
Не указаны поля для обновления.
```

**Поврежденный заголовок CSV-файла:**

Если вручную изменить заголовок в `data/lab09/students.csv` на `fio,date,group,gpa`, любая команда выдаст:

*Ожидаемый вывод (stderr):*

```text
Ошибка: Неверный заголовок CSV. Ожидался: ('fio', 'birthdate', 'group', 'gpa'), получен: ['fio', 'date', 'group', 'gpa']
```

**Попытка обновить несуществующего студента:**

```powershell
python -m src.lab09.cli_students update --fio "Несуществующий Студент" --gpa 4.0
```

*Ожидаемый вывод (stderr):*

```text
Ошибка: Студент с ФИО Несуществующий Студент не найден.
```

---

## Итоговый `students.csv`

После выполнения всех успешных команд и удаления одной записи файл `data/lab09/students.csv` имеет следующий вид:

```csv
fio,birthdate,group,gpa
Иванов Иван Иванович,2007-10-10,БИВТ-26-6-1,4.7
Петрова Анна Сергеевна,2006-12-01,БИВТ-26-6-1,4.9
Козлова Мария Андреевна,2007-05-14,БИВТ-26-6-2,4.5
```