# Базовые классы для системы управления студентами и преподавателями


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}  # {course_name: [grades]}

    def rate_lecture(self, lecturer, course, grade):
        """Студент выставляет оценку лектору за лекцию (1-10 баллов)"""
        # Проверяем, что это лектор, курс есть у лектора и у студента
        if not isinstance(lecturer, Lecturer):
            return "Ошибка"

        if course not in lecturer.courses_attached:
            return "Ошибка"

        if course not in self.courses_in_progress:
            return "Ошибка"

        # Добавляем оценку в словарь лектора
        if course in lecturer.grades:
            lecturer.grades[course].append(grade)
        else:
            lecturer.grades[course] = [grade]

    def __str__(self):
        avg_grade = self._calculate_average_grade()
        courses_in_progress = ", ".join(self.courses_in_progress) if self.courses_in_progress else "нет"
        finished_courses = ", ".join(self.finished_courses) if self.finished_courses else "нет"

        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {avg_grade}\n"
            f"Курсы в процессе изучения: {courses_in_progress}\n"
            f"Завершенные курсы: {finished_courses}"
        )

    def _calculate_average_grade(self):
        """Вычисляет среднюю оценку за все домашние задания"""
        if not self.grades:
            return 0

        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

    def __lt__(self, other):
        """Сравнение студентов по средней оценке за домашние задания"""
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() < other._calculate_average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() <= other._calculate_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() > other._calculate_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() >= other._calculate_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() == other._calculate_average_grade()

    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._calculate_average_grade() != other._calculate_average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student, course, grade):
        """Выставление оценки студенту за домашнее задание"""
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"


class Lecturer(Mentor):
    """Лектор - преподаватель, читающий лекции"""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}  # {course_name: [grades]}

    def _calculate_average_grade(self):
        """Вычисляет среднюю оценку за все лекции"""
        if not self.grades:
            return 0

        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

    def __str__(self):
        avg_grade = self._calculate_average_grade()
        return f"Имя: {self.name}\n" f"Фамилия: {self.surname}\n" f"Средняя оценка за лекции: {avg_grade}"

    def __lt__(self, other):
        """Сравнение лекторов по средней оценке за лекции"""
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() < other._calculate_average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() <= other._calculate_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() > other._calculate_average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() >= other._calculate_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() == other._calculate_average_grade()

    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._calculate_average_grade() != other._calculate_average_grade()


class Reviewer(Mentor):
    """Ревьюер (эксперт) - проверяет домашние задания"""

    def __str__(self):
        return f"Имя: {self.name}\n" f"Фамилия: {self.surname}"


# Задание 1.
print("Задание 1.")
lecturer = Lecturer("Иван", "Иванов")
reviewer = Reviewer("Пётр", "Петров")

print(f"isinstance(lecturer, Mentor): {isinstance(lecturer, Mentor)}")
assert isinstance(lecturer, Mentor) is True
print(f"isinstance(reviewer, Mentor): {isinstance(reviewer, Mentor)}")
assert isinstance(reviewer, Mentor) is True
print(f"lecturer.courses_attached: {lecturer.courses_attached}")
print(f"reviewer.courses_attached: {reviewer.courses_attached}")
print()

# Задание 2.
print("Задание 2.")
lecturer = Lecturer("Иван", "Иванов")
reviewer = Reviewer("Пётр", "Петров")
student = Student("Алёхина", "Ольга", "Ж")

student.courses_in_progress += ["Python", "Java"]
lecturer.courses_attached += ["Python", "C++"]
reviewer.courses_attached += ["Python", "C++"]

print(f'student.rate_lecture(lecturer, "Python", 7): {student.rate_lecture(lecturer, "Python", 7)}')
print(f'student.rate_lecture(lecturer, "Java", 8): {student.rate_lecture(lecturer, "Java", 8)}')
print(f'student.rate_lecture(lecturer, "С++", 8): {student.rate_lecture(lecturer, "С++", 8)}')
print(f'student.rate_lecture(reviewer, "Python", 6): {student.rate_lecture(reviewer, "Python", 6)}')

print(f"lecturer.grades: {lecturer.grades}")  # {'Python': [7]}
print()

# Задание 3.
print("Задание 3.")
lecturer1 = Lecturer("Иван", "Иванов")
lecturer2 = Lecturer("Сергей", "Сергеев")
reviewer1 = Reviewer("Пётр", "Петров")
reviewer2 = Reviewer("Анна", "Аннина")

student1 = Student("Алёхина", "Ольга", "Ж")
student2 = Student("Петров", "Иван", "М")

lecturer1.courses_attached = ["Python", "Git"]
lecturer1.grades = {"Python": [9, 10], "Git": [8, 9, 10]}

student1.courses_in_progress = ["Python", "Git"]
student1.finished_courses = ["Введение в программирование"]
student1.grades = {"Python": [9, 10, 10], "Git": [8, 9, 10]}

print("Вывод Лектора:")
print(lecturer1)

print("Вывод Ревьюера:")
print(reviewer1)

print("Вывод Студента:")
print(student1)

print("Сравнение лекторов")
lecturer2.courses_attached = ["Python", "Java"]
lecturer2.grades = {"Python": [7, 8, 9], "Java": [6, 7]}

print(f"lecturer1 > lecturer2: {lecturer1 > lecturer2}")
print(f"lecturer1 < lecturer2: {lecturer1 < lecturer2}")
print(f"lecturer1 == lecturer2: {lecturer1 == lecturer2}")
print(f"Средняя оценка lecturer1: {lecturer1._calculate_average_grade()}")
print(f"Средняя оценка lecturer2: {lecturer2._calculate_average_grade()}")

print("Сравнение студентов")
student2.courses_in_progress = ["Python"]
student2.courses_in_progress = ["Java"]
student2.grades = {"Python": [7, 8], "Java": [6]}

print(f"student1 > student2: {student1 > student2}")
print(f"student1 < student2: {student1 < student2}")
print(f"student1 == student2: {student1 == student2}")
print(f"Средняя оценка student1: {student1._calculate_average_grade()}")
print(f"Средняя оценка student2: {student2._calculate_average_grade()}")
print()

# Задание 4.
print("Задание 4.")
lecturer_1 = Lecturer("Алексей", "Смирнов")
lecturer_2 = Lecturer("Ирина", "Кузнецова")

reviewer_1 = Reviewer("Борис", "Волков")
reviewer_2 = Reviewer("Елена", "Соколова")

student_1 = Student("Максим", "Новиков", "М")
student_2 = Student("Виктория", "Морозова", "Ж")

lecturer_1.courses_attached = ["Python", "Django"]
lecturer_2.courses_attached = ["Python", "C++"]

reviewer_1.courses_attached = ["Python", "Django"]
reviewer_2.courses_attached = ["Python", "C++"]

student_1.courses_in_progress = ["Python", "Django"]
student_2.courses_in_progress = ["Python", "C++"]

print("Выставляем оценки студентам за домашние задания:")
reviewer_1.rate_hw(student_1, "Python", 8)
reviewer_1.rate_hw(student_1, "Python", 9)
reviewer_1.rate_hw(student_1, "Django", 7)
reviewer_1.rate_hw(student_1, "Django", 8)

reviewer_2.rate_hw(student_2, "Python", 9)
reviewer_2.rate_hw(student_2, "Python", 9)
reviewer_2.rate_hw(student_2, "C++", 7)
reviewer_2.rate_hw(student_2, "C++", 8)

print("Выставляем оценки лекторам за лекции:")
student_1.rate_lecture(lecturer_1, "Python", 9)
student_1.rate_lecture(lecturer_1, "Python", 8)
student_1.rate_lecture(lecturer_1, "Django", 8)

student_2.rate_lecture(lecturer_2, "Python", 8)
student_2.rate_lecture(lecturer_2, "Python", 9)
student_2.rate_lecture(lecturer_2, "C++", 8)

print(f"\nОценки студента {student_1.name}: {student_1.grades}")
print(f"Оценки студента {student_2.name}: {student_2.grades}")
print(f"Оценки лектора {lecturer_1.name}: {lecturer_1.grades}")
print(f"Оценки лектора {lecturer_2.name}: {lecturer_2.grades}")


def average_hw_grade(students, course):
    """
    Подсчитывает среднюю оценку за домашние задания по всем студентам
    в рамках конкретного курса.

    Args:
        students (list): Список студентов
        course (str): Название курса

    Returns:
        float: Средняя оценка (или 0, если оценок нет)
    """
    all_grades = []

    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])

    if not all_grades:
        return 0

    return round(sum(all_grades) / len(all_grades), 1)


def average_lecture_grade(lecturers, course):
    """
    Подсчитывает среднюю оценку за лекции всех лекторов
    в рамках конкретного курса.

    Args:
        lecturers (list): Список лекторов
        course (str): Название курса

    Returns:
        float: Средняя оценка (или 0, если оценок нет)
    """
    all_grades = []

    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if not all_grades:
        return 0

    return round(sum(all_grades) / len(all_grades), 1)


students_list = [student_1, student_2]
lecturers_list = [lecturer_1, lecturer_2]

print("Средние оценки по курсам:")
print(f'Средняя оценка за ДЗ по "Python": {average_hw_grade(students_list, "Python")}')
print(f'Средняя оценка за ДЗ по "Django": {average_hw_grade(students_list, "Django")}')
print(f'Средняя оценка за ДЗ по "C++": {average_hw_grade(students_list, "C++")}')

print(f'\nСредняя оценка за лекции по "Python": {average_lecture_grade(lecturers_list, "Python")}')
print(f'Средняя оценка за лекции по "Django": {average_lecture_grade(lecturers_list, "Django")}')
print(f'Средняя оценка за лекции по "C++": {average_lecture_grade(lecturers_list, "C++")}')
