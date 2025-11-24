import csv
from student_repository import *

if __name__ == '__main__':
    repository = Student_repository('users.csv')
    students = repository.get_all()
    for i in students:
        print(i)

print(repository.get_by_id(2))
student = Student(5, "Alice",32)
repository.add(student)