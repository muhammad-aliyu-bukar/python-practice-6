def list_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(list_sum([1, 2, 3, 4]))
#Could've use the sum() func
#but i looped it start from 0 then introduce the no. in +=num