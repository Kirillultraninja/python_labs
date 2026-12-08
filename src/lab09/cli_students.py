import argparse
import sys
from src.lab09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
    stats,
    ensure_storage,
)
from src.lab08.models import format_student

DEFAULT_DB = "data/lab09/students.csv"


def main():
    parser = argparse.ArgumentParser(description="CLI для работы с базой студентов")
    parser.add_argument(
        "--db", default=DEFAULT_DB, help="Путь к CSV-файлу с базой студентов"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    p_add = subparsers.add_parser("add", help="Добавить студента")
    p_add.add_argument("--fio", required=True, help="ФИО")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", type=float, required=True, help="Средний балл (0–5)")

    # list
    p_list = subparsers.add_parser("list", help="Показать список студентов")
    p_list.add_argument("--sort", choices=["fio", "gpa"], default=None, help="Сортировка")

    # find
    p_find = subparsers.add_parser("find", help="Поиск студентов по ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # remove
    p_remove = subparsers.add_parser("remove", help="Удалить студента по ФИО")
    p_remove.add_argument("--fio", required=True, help="ФИО для удаления")

    # update
    p_update = subparsers.add_parser("update", help="Обновить данные студента")
    p_update.add_argument("--fio", required=True, help="ФИО студента")
    p_update.add_argument("--gpa", type=float, default=None, help="Новый средний балл")
    p_update.add_argument("--group", default=None, help="Новая группа")
    p_update.add_argument("--birthdate", default=None, help="Новая дата рождения")

    # stats (дополнительное задание)
    p_stats = subparsers.add_parser("stats", help="Статистика по студентам")

    args = parser.parse_args()
    db_path = args.db

    try:
        ensure_storage(db_path)

        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(db_path, student)
            print(f"Студент {args.fio} добавлен.")

        elif args.command == "list":
            students = list_students(db_path, sort_by=args.sort)
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            results = find_students(db_path, args.q)
            for s in results:
                print(format_student(s))

        elif args.command == "remove":
            count = remove_student(db_path, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate
            if not fields:
                print("Не указаны поля для обновления.", file=sys.stderr)
                sys.exit(1)
            updated = update_student(db_path, args.fio, **fields)
            if updated:
                print(f"Данные студента {args.fio} обновлены.")
            else:
                print(f"Студент с ФИО {args.fio} не найден.", file=sys.stderr)
                sys.exit(1)

        elif args.command == "stats":
            st = stats(db_path)
            print(f"Всего студентов: {st['count']}")
            if st["count"] > 0:
                print(f"Минимальный GPA: {st['min_gpa']}")
                print(f"Максимальный GPA: {st['max_gpa']}")
                print(f"Средний GPA: {st['avg_gpa']:.2f}")
                print("Группы:")
                for g, cnt in st["groups"].items():
                    print(f"  {g}: {cnt}")
                print("Топ-5 студентов:")
                for s in st["top_5_students"]:
                    print(f"  {s['fio']} — {s['gpa']}")
            else:
                print("Нет данных.")

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()