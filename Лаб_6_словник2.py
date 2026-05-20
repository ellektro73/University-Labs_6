import sys

students_group = {
    "1": {
        "pib": "Арцаблюк Роман Володимирович",
        "group": "ІТд-41с",
        "course": 2,
        "grades": {"Програмування": 95, "Вища математика": 82, "Філософія": 75},
        "scholarship": True
    },
    "2": {
        "pib": "Загребельний Іван Михайлович",
        "group": "КНдн-45",
        "course": 2,
        "grades": {"Програмування": 98, "Вища математика": 95, "Філософія": 100},
        "scholarship": True
    },
    "3": {
        "pib": "Закіров Кирило Тимурович",
        "group": "ІТд-41с",
        "course": 2,
        "grades": {"Програмування": 62, "Вища математика": 60, "Філософія": 65},
        "scholarship": False
    },
    "4": {
        "pib": "Назарчук Андрій Юрійович",
        "group": "КНдн-45",
        "course": 2,
        "grades": {"Програмування": 88, "Вища математика": 90, "Філософія": 85},
        "scholarship": True
    },
    "5": {
        "pib": "Пилипенко Олексій Євгенович",
        "group": "ІТд-41с",
        "course": 2,
        "grades": {"Програмування": 62, "Вища математика": 60, "Філософія": 65},
        "scholarship": False
    },
    "6": {
        "pib": "Пирогова Анастасія Андріївна",
        "group": "КНд-45с",
        "course": 2,
        "grades": {"Програмування": 62, "Вища математика": 60, "Філософія": 65},
        "scholarship": False
    },
    "7": {
        "pib": "Хвостик Олександр Дмитрович",
        "group": "КНд-41с",
        "course": 2,
        "grades": {"Програмування": 62, "Вища математика": 60, "Філософія": 65},
        "scholarship": False
    }
}


def print_students(data):
    """Функція для виведення на екран усіх значень словника у вигляді таблиці"""
    if not data:
        print("\nБаза даних студентів порожня.")
        return

    print("\n" + "=" * 90)
    print(f"{'ID':<4} | {'ПІБ Студента':<28} | {'Група':<6} | {'Курс':<4} | {'Стипендія':<9} | {'Предмети та оцінки'}")
    print("=" * 90)

    for student_id, info in data.items():
        grades_str = ", ".join([f"{subj}: {score}" for subj, score in info['grades'].items()])
        scholarship_status = "Так" if info['scholarship'] else "Ні"

        print(
            f"{student_id:<4} | {info['pib']:<28} | {info['group']:<6} | {info['course']:<4} | {scholarship_status:<9} | {grades_str}")
    print("=" * 90)


def add_student(data):
    """Функція додавання нового студента до словника з обробкою винятків"""
    print("\n--- [Пилипенко О.Є.] Додавання нового студента ---")

    student_id = input("Введіть новий унікальний ID студента: ").strip()

    if student_id in data:
        print(f"Помилка: Студент з ID {student_id} вже існує в базі!")
        return

    pib = input("Введіть ПІБ студента: ").strip()
    if not pib:
        print("Помилка: ПІБ не може бути порожнім!")
        return

    group = input("Введіть номер групи: ").strip()

    try:
        course = int(input("Введіть курс (число): "))
    except ValueError:
        print("Помилка: Курс повинен бути цілим числом!")
        return

    grades = {}
    print("Введіть предмети та оцінки (для завершення залиште назву предмета порожньою):")
    while True:
        subject = input("  Назва предмета: ").strip()
        if not subject:
            break
        try:
            score = int(input(f"  Оцінка з '{subject}': "))
            if score < 0 or score > 100:
                print("  Помилка: оцінка має бути від 0 до 100. Спробуйте знову.")
                continue
            grades[subject] = score
        except ValueError:
            print("  Помилка: оцінка має бути числом!")
            continue

    sch_input = input("Чи отримує студент стипендію? (так/ні): ").strip().lower()
    scholarship = True if sch_input == 'так' else False

    data[student_id] = {
        "pib": pib,
        "group": group,
        "course": course,
        "grades": grades,
        "scholarship": scholarship
    }
    print(f"Студента '{pib}' успішно додано до бази даних.")


def sort_and_view_students(data):

    print("\n--- [Студент 2] Перегляд даних за відсортованим рейтингом (середній бал) ---")

    if not data:
        print("Словник порожній. Немає даних для сортування.")
        return

    def get_average_score(student_info):
        grades = student_info["grades"]
        if not grades:
            return 0
        return sum(grades.values()) / len(grades)

    sorted_list = sorted(data.items(), key=lambda item: get_average_score(item[1]), reverse=True)

    print("=" * 85)
    print(f"{'Місце':<5} | {'ID':<4} | {'ПІБ Студента':<28} | {'Група':<6} | {'Середній бал'}")
    print("=" * 85)

    for index, (student_id, info) in enumerate(sorted_list, start=1):
        avg = get_average_score(info)
        print(f"{index:<5} | {student_id:<4} | {info['pib']:<28} | {info['group']:<6} | {avg:.2f}")
    print("=" * 85)


def delete_student(data):

    print("\n--- [Студент 3] Видалення студента з бази даних ---")

    student_id = input("Введіть ID студента, якого потрібно видалити: ").strip()

    try:

        student_name = data[student_id]["pib"]
        del data[student_id]
        print(f"Студента '{student_name}' (ID: {student_id}) успішно видалено зі словника.")

    except KeyError:
        print(f"Помилка видалення: Студента з ID '{student_id}' не знайдено в базі даних!")


def main():
    while True:
        print("\n" + "~" * 30)
        print("       МЕНЮ БД 'СТУДЕНТ'")
        print("~" * 30)
        print("1. Вивести весь список студентів")
        print("2. Додати нового студента [Робота Пилипенко О.Є.]")
        print("3. Сортувати студентів за середнім балом [Робота Студента 2]")
        print("4. Видалити студента за ID [Робота Студента 3]")
        print("5. Вийти з програми")
        print("~" * 30)

        choice = input("Оберіть дію (1-5): ").strip()

        if choice == "1":
            print_students(students_group)
        elif choice == "2":
            add_student(students_group)
        elif choice == "3":
            sort_and_view_students(students_group)
        elif choice == "4":
            delete_student(students_group)
        elif choice == "5":
            print("\nРоботу завершено.")
            sys.exit()
        else:
            print("Некоректне введення! Будь ласка, введіть число від 1 до 5.")


if __name__ == "__main__":
    main()