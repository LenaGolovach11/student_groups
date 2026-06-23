class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


class Group:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.student = student
        self.students.append(self.student)
        print(
            f"Вы добавили {self.student.name} в список студентов группы '{self.name}'"
        )

    def show_all(self):
        if len(self.students) != 0:
            print()
            print(f"Студенты группы '{self.name}':")
            for i in range(len(self.students)):
                print(
                    f"Студент №{i+1}: {self.students[i].name}, оценка '{self.students[i].grade}'"
                )
        else:
            print(f"Студенты в {self.name} еще не были добавлены")
        print()


stud1 = Student("Иван", 5)
stud2 = Student("Коля", 4)
stud3 = Student("Женя", 3)
stud4 = Student("Саша", 5)

klass4 = Group("4 класс")
klass6 = Group("6 класс")

klass4.show_all()
klass4.add_student(stud1)
klass4.add_student(stud3)
klass4.show_all()

klass6.show_all()
klass6.add_student(stud2)
klass6.add_student(stud4)
klass6.show_all()
