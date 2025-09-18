def student_grades(records):
    result = {}
    for name, grade in records:
        if name not in result:
            result[name] = []
        result[name].append(grade)
    for name in result:
        grades = result[name]
        result[name] = sum(grades) / len(grades)
    return result

records = [("Alice", 90), ("Bob", 80), ("Alice", 100), ("Bob", 70), ("Charlie", 85)]
print(student_grades(records))


def student_grades(records):
    grades = {}
    for name, grade in records:
        if name in grades:
            grades[name].append(grade)
        else:
            grades[name] = [grade]
    average_grades = {name: sum(grades[name]) / len(grades[name]) for name in grades}
    return average_grades

records = [("Alice", 90), ("Bob", 80), ("Alice", 100), ("Bob", 70), ("Charlie", 85)]
print(student_grades(records))

#some i write things that i even explained this is one of those scenerios i solve it and solve it 
#i know wrote but i would like some input on this one