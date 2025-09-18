def student_records(data):
    for name, age in data:
        print(f"Name: {name}, Age: {age}")

students = [("Alice", 20), ("Bob", 22), ("Charlie", 19)]
student_records(students)
