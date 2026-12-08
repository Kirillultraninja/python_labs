import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    """Создаёт файл с заголовком, если его ещё нет или если он пустой."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Проверяем: либо файла нет, либо его размер равен 0 байт
    if not path.exists() or path.stat().st_size == 0:
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADER)


def load_students(path):
    """Читает все записи из CSV, проверяет заголовок и валидирует каждую строку."""
    ensure_storage(path)
    rows = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(HEADER):
            raise ValueError(
                f"Неверный заголовок CSV. Ожидался: {HEADER}, получен: {reader.fieldnames}"
            )
        for row in reader:
            # Проверка на лишние или пропущенные колонки
            if None in row or set(row.keys()) != set(HEADER):
                raise ValueError(f"Некорректная строка CSV: {row}")
            try:
                # --- ИСПРАВЛЕНИЕ ---
                # Конвертируем строку из CSV обратно в число перед проверкой
                if "gpa" in row and row["gpa"] is not None:
                    row["gpa"] = float(row["gpa"]) 
                # -------------------
                
                rec = student_from_dict(row)
                validate_student(rec)
                rows.append(rec)
            except ValueError as e:
                raise ValueError(f"Ошибка в строке {row}: {e}")
    return rows


def save_students(path, students):
    """Перезаписывает файл целиком переданным списком студентов."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        for rec in students:
            writer.writerow(rec)


def add_student(path, student):
    """Добавляет студента после валидации и проверки на дубликат по ФИО."""
    existing = load_students(path)
    if any(s["fio"] == student["fio"] for s in existing):
        raise ValueError(f"Студент с ФИО '{student['fio']}' уже существует")
    validate_student(student)
    existing.append(student)
    save_students(path, existing)


def list_students(path, sort_by=None):
    """Возвращает список студентов с опциональной сортировкой по 'fio' или 'gpa'."""
    students = load_students(path)
    if sort_by is None:
        return students
    if sort_by not in ("fio", "gpa"):
        raise ValueError(f"Неизвестный ключ сортировки: {sort_by}")
    return sorted(students, key=lambda s: s[sort_by])


def find_students(path, substr):
    """Поиск по подстроке в ФИО без учёта регистра."""
    students = load_students(path)
    substr_lower = substr.lower()
    return [s for s in students if substr_lower in s["fio"].lower()]


def remove_student(path, fio):
    """Удаляет все записи с указанным ФИО и возвращает количество удалённых."""
    students = load_students(path)
    new_students = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(new_students)
    if removed_count > 0:
        save_students(path, new_students)
    return removed_count


def update_student(path, fio, **fields):
    """
    Обновляет поля первой записи с указанным ФИО.
    Возвращает True, если запись найдена, иначе False.
    Неизвестный ключ вызывает KeyError. Результат валидируется.
    """
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле: {key}")
    students = load_students(path)
    for i, s in enumerate(students):
        if s["fio"] == fio:
            updated = s.copy()
            updated.update(fields)
            validate_student(updated)
            students[i] = updated
            save_students(path, students)
            return True
    return False


def stats(path):
    """
    Дополнительное задание: возвращает статистику по студентам.
    """
    students = load_students(path)
    if not students:
        return {
            "count": 0,
            "min_gpa": None,
            "max_gpa": None,
            "avg_gpa": None,
            "groups": {},
            "top_5_students": [],
        }
    gpas = [s["gpa"] for s in students]
    groups = {}
    for s in students:
        groups[s["group"]] = groups.get(s["group"], 0) + 1
    sorted_by_gpa = sorted(students, key=lambda s: s["gpa"], reverse=True)
    top_5 = [{"fio": s["fio"], "gpa": s["gpa"]} for s in sorted_by_gpa[:5]]
    return {
        "count": len(students),
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": sum(gpas) / len(gpas),
        "groups": groups,
        "top_5_students": top_5,
    }