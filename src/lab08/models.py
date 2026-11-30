from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def _check_fio(fio):
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("fio must be a non-empty string")


def _check_group(group):
    if not isinstance(group, str) or not group.strip():
        raise ValueError("group must be a non-empty string")


def _check_birthdate(birthdate):
    if not isinstance(birthdate, str):
        raise ValueError("birthdate must be a string")
    try:
        b = date.fromisoformat(birthdate)
    except ValueError as e:
        raise ValueError(f"invalid birthdate: {e}") from e
    if b > date.today():
        raise ValueError("birthdate cannot be in the future")


def _check_gpa(gpa):
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number (int or float), not bool")
    if not (0 <= gpa <= 5):
        raise ValueError("gpa must be between 0 and 5")


def validate_student(rec: dict) -> None:
    if not isinstance(rec, dict):
        raise ValueError("record must be a dict")
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError(
            f"record must have exactly keys {STUDENT_FIELDS}, "
            f"got {tuple(rec.keys())}"
        )
    _check_fio(rec["fio"])
    _check_birthdate(rec["birthdate"])
    _check_group(rec["group"])
    _check_gpa(rec["gpa"])


def make_student(fio, birthdate, group, gpa) -> dict:
    # Приводим gpa к float после проверки типа
    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa must be a number (int or float), not bool")
    gpa = float(gpa)
    rec = {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}
    validate_student(rec)
    return rec


def student_age(rec: dict, today: date | None = None) -> int:
    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    # Полных лет: вычитаем год, и если день рождения ещё не наступил — ещё один
    age = today.year - b.year - ((today.month, today.day) < (b.month, b.day))
    return age


def format_student(rec: dict) -> str:
    validate_student(rec)
    fio = rec["fio"]
    parts = fio.split()
    if len(parts) >= 2:
        last = parts[0]
        initials = "".join(p[0] + "." for p in parts[1:])
        fio_short = f"{last} {initials}"
    else:
        fio_short = fio
    age = student_age(rec)
    return f"{fio_short} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"


def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return dict(rec)  # копия


def student_from_dict(d: dict) -> dict:
    if not isinstance(d, dict):
        raise ValueError("input must be a dict")
    missing = [k for k in STUDENT_FIELDS if k not in d]
    if missing:
        raise ValueError(f"missing fields: {missing}")
    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


# ★ Дополнительное задание
def update_student(rec: dict, **fields) -> dict:
    validate_student(rec)
    new_rec = dict(rec)
    for key, value in fields.items():
        if key not in STUDENT_FIELDS:
            raise KeyError(f"unknown field: {key}")
        new_rec[key] = value
    # Приводим gpa к float, если он был изменён
    if "gpa" in new_rec:
        if isinstance(new_rec["gpa"], bool) or not isinstance(new_rec["gpa"], (int, float)):
            raise ValueError("gpa must be a number (int or float), not bool")
        new_rec["gpa"] = float(new_rec["gpa"])
    validate_student(new_rec)
    return new_rec


def students_from_csv(path: str) -> list[dict]:
    import csv
    result = []
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["gpa"] = float(row["gpa"])  # из CSV gpa приходит строкой
            result.append(student_from_dict(row))
    return result