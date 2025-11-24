import csv
class Student:
    def __init__(self,id, name, age):
        self.__id = id
        self.__name = name
        self.__age = age


    def __str__(self):
        return f"{self.__id}: {self.__name} - {self.__age}"

    def __dict__(self):
        return {"id": self.__id,
                "name": self.__name,
                "age": self.__age}




class Student_repository:
    def __init__(self, path):
        self.__path = path

    def get_all(self):
        students = list()
        with open(self.__path, "r", encoding="UTF-8") as file:
            reader = csv.reader(file)
            for row in reader:
                student = Student(int(row[0]), row[1], int(row[2]))
                students.append(student)
        return students

    def get_by_id(self, id):
        with open(self.__path, 'r', encoding="UTF-8") as file:
            reader = csv.reader(file)
            for row in reader:
                if int(row[0]) == int(id):
                    return row

    def add(self, student):
        with open(self.__path, 'a', encoding="UTF-8") as file:
            writer = csv.DictWriter(file, ['id', 'name', 'age'])
            writer.writerow(student.__dict__())

    def update(self, student):
        students = self.get_all
        for i in students:
            if i.id == student.id:
                i = student

    def write_all(self, student):
        with open(self.__path, 'a', encoding="UTF-8") as file:
            writer = csv.DictWriter(file, ['id', 'name', 'age'])
            for i in students:
                writer.writerow(student.__dict__())

