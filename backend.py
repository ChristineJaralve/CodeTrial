# backend.py - handles data logic

students = []

def add_student(name, age):
    student = {"name": name, "age": age}
    students.append(student)
    return student

def view_students():
    return students

def remove_student(index):
    if 0 <= index < len(students):
        return students.pop(index)
    else:
        return None
