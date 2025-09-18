def most_common_word(text):
    words = text.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    most_common = None
    max_count = 0
    for word, count in counts.items():
        if count > max_count:
            most_common = word
            max_count = count
    return most_common

print(most_common_word("apple banana apple orange banana apple"))

#this one uses splite() to split the input strings into a list of word
#it then count the occurence of every word 