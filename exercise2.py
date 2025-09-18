def find_max(numbers):
    maximum = numbers[0]
    for num in numbers:
        if num > maximum:
            maximum = num
    return maximum

if __name__ == "__main__":
    print(find_max([5, 8, 2, 10, 3]))
#the func campare the no. against each other if find a bigger number it drop the lower no. and campare it to another no.