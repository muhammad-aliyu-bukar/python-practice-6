def count_occurrences(lst, item):
    count = 0
    for element in lst:
        if element == item:
            count += 1
    return count

print(count_occurrences([1, 2, 2, 3, 2, 4], 2))
#could've use the count()
#use a loop  to count how many times a num appeared in the list 
#this one counts how many time 2 appears in the list