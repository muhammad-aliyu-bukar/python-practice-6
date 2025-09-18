def reverse_dict(d):
    result = {}
    for key, value in d.items():
        result[value] = key
    return result

print(reverse_dict({'a': 1, 'b': 2, 'c': 3}))

def reverse_dict(d):
    result = {}
    for k, v in d.items():
        result[v] = k
    return result

print(reverse_dict({'a': 1, 'b': 2, 'c': 3}))

#another one sir this one about using calling named variable key and value
#is better to the full name or just the first alphabet 
# bcox i feel they both may have some downside
#like using k and V may be troublesome if some is working on the code and does'n know what they meant.