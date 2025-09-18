def remove_duplicates(lst):
    new_list = []
    for item in lst:
        if item not in new_list:
            new_list.append(item)
    return new_list

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

""" def remove_duplicates(lst):
    seen = set()
    return [x for x in lst if not (x in seen or seen.add(x))]

print (remove_duplicates([1, 2, 2, 3, 4, 4, 5])) """


#sir i need some advices here so as you see i same but different method to solve problem
#sir which is more practical to implement in a project and which is up to standard 
#to type  lst is just small latters Lst this took me long to figure out