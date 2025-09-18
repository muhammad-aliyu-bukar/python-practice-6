def swap(a, b):
    return b, a

x, y = swap(3, 7)
print(x, y)


#directly using turple packing and unpacking 
x, y = 3, 7
x, y =y, x
print(x, y)

#this method solve the problem with needing a saparete func
