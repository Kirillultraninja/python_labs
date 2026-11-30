import json

from .models import student_from_dict, student_to_dict


def students_to_json(students: list[dict], path: str) -> None:
    data = [student_to_dict(s) for s in students]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def students_from_json(path: str, policy: str = "skip") -> list[dict]:
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of student records")

    result = []
    skipped = 0
    for idx, item in enumerate(data):
        try:
            rec = student_from_dict(item)
            result.append(rec)
        except ValueError as e:
            if policy == "strict":
                raise ValueError(f"record {idx} invalid: {e}") from e
            elif policy == "skip":
                skipped += 1
                print(f"Skipping record {idx}: {e}")
            else:
                raise ValueError("policy must be 'strict' or 'skip'")

    if skipped:
        print(f"Skipped {skipped} invalid record(s)")
    return result