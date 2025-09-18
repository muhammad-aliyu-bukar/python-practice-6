def sort_by_second(tuples):
    for z in range(len(tuples)):
        for y in range(z + 1, len(tuples)):
            if tuples[z][1] > tuples[y][1]:
                tuples[z], tuples[y] = tuples[y], tuples[z]
    return tuples

pairs = [(1, 3), (2, 2), (4, 1)]
print(sort_by_second(pairs))
