
import struct

class Student:
    def __init__(self, name="", age=0, grade=0.0):
        self.name = name
        self.age = age
        self.grade = grade
    
    def __str__(self):
        return f"Имя: {self.name}, Возраст: {self.age}, Оценка: {self.grade:.2f}"

def write_students_to_file(students, filename):
    with open(filename, 'wb') as file:
        for student in students:
            name_bytes = student.name.encode('utf-8')
            name_bytes = name_bytes[:50].ljust(50, b'\x00')
            file.write(name_bytes)
            file.write(struct.pack('i', student.age))
            file.write(struct.pack('f', student.grade))

def read_students_from_file(filename):
    students = []    
    with open(filename, 'rb') as file:
        while True:
            name_bytes = file.read(50)
            if not name_bytes:
                break
            name = name_bytes.decode('utf-8').rstrip('\x00')
            age_bytes = file.read(4)
            grade_bytes = file.read(4)
            
            if not age_bytes or not grade_bytes:
                break
            
            age = struct.unpack('i', age_bytes)[0]
            grade = struct.unpack('f', grade_bytes)[0]           
            student = Student(name, age, grade)
            students.append(student)    
    return students

def create_sample_students():
    names = ["Анна", "Борис", "Владимир", "Генадий",
             "Дмитрий", "Ева", "Жанна", "Зоя",
             "Иван", "Ксения", "Лев", "Мария",
        "Николай", "Ольга", "Павел", "Роман"]    
    students = []
    for i in range(16):
        age = 17 + (i % 6)
        grade = 3 + (i % 3) + (i % 10) / 10.0
        student = Student(names[i], age, round(grade, 2))
        students.append(student)    
    return students

def main():
    filename = "students.bin"    
    print("\n1. Создание 16 студентов")
    students = create_sample_students()
    for i, s in enumerate(students):
        print(f"  {i+1}. {s}")
    
    print("\n2. Запись в бинарный файл")
    write_students_to_file(students, filename)
    print(f"Данные записаны в файл: {filename}")    
    print("\n3. чтение из бинарного файла")
    loaded_students = read_students_from_file(filename)
    for i, s in enumerate(loaded_students):
        print(f"  {i+1}. {s}")
    
    print(f"\n4. Проверка")
    print(f"   Записано студентов: {len(students)}")
    print(f"   Прочитано студентов: {len(loaded_students)}")
    
    if len(students) == len(loaded_students):
        print("Количество студентов совпадает")
    else:
        print("Количество студентов НЕ совпадает")

if __name__ == "__main__":
    main()
