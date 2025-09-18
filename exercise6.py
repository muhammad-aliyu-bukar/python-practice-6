def word_lengths(words):
    word_lengths = {}
    for word in words:
        word_lengths[word] = len(word)
    return word_lengths

print(word_lengths(["apple", "banana", "cat"]))

#dictionary comprehension