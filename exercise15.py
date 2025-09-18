def word_frequency(text):
    words = text.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return sorted (counts.items(), key=lambda x: x[1], reverse=True)

print(word_frequency("apple banana apple orange banana apple"))


def word_frequency(text):
    words = text.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    freq_list = []
    for word, count in counts.items():
        freq_list.append((word, count))
    for z in range(len(freq_list)):
        for y in range(z + 1, len(freq_list)):
            if freq_list[z][1] < freq_list[y][1]:
                freq_list[z], freq_list[y] = freq_list[y], freq_list[z]
    return freq_list

if __name__ == "__main__":
    print(word_frequency("apple banana apple orange banana apple"))
