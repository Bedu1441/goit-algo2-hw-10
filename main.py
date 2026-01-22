from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Set, Optional


@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: Set[str]
    assigned_subjects: Set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        # Нормалізація предметів (про всяк випадок)
        self.can_teach_subjects = set(self.can_teach_subjects)
        self.assigned_subjects = set(self.assigned_subjects)


def create_schedule(subjects: Set[str], teachers: List[Teacher]) -> Optional[List[Teacher]]:
    """
    Жадібний алгоритм покриття множини:
    На кожному кроці обираємо викладача, який покриває найбільше ще не покритих предметів.
    Якщо таких кілька — обираємо наймолодшого (мінімальний age).
    Повертаємо список викладачів, яким призначено предмети (assigned_subjects).
    Якщо покрити всі предмети неможливо — повертаємо None.
    """
    uncovered = set(subjects)
    schedule: List[Teacher] = []

    # Скидаємо призначення (на випадок повторного виклику)
    for t in teachers:
        t.assigned_subjects.clear()

    while uncovered:
        best_teacher: Optional[Teacher] = None
        best_covers: Set[str] = set()

        for t in teachers:
            covers = t.can_teach_subjects & uncovered
            if not covers:
                continue

            # Критерій 1: максимальне покриття
            # Критерій 2: наймолодший
            if (len(covers) > len(best_covers)) or (
                len(covers) == len(best_covers) and best_teacher is not None and t.age < best_teacher.age
            ) or (best_teacher is None):
                best_teacher = t
                best_covers = covers

        if best_teacher is None:
            # Немає викладача, який може покрити ще хоч один предмет
            return None

        # Призначаємо цьому викладачу всі предмети, які він покриває з непокритих
        best_teacher.assigned_subjects = set(best_covers)
        schedule.append(best_teacher)

        # Оновлюємо непокриті предмети
        uncovered -= best_covers

        # Щоб уникнути повторного вибору того ж викладача (не обов'язково, але логічно для розкладу)
        teachers = [t for t in teachers if t is not best_teacher]

    return schedule


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    # Список викладачів
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", {"Математика", "Фізика"}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", {"Інформатика", "Математика"}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", {"Фізика", "Інформатика"}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
