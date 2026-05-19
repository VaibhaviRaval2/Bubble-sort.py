import random
# create random list of numbers
number = []
for i in range(5):
    number.append(random.randint(1,50))
print("Original list: ")
print(number)
# bubble sort algorithm 
for i in range(len(number)):
    for j in range(0, len(number) - i - 1):
        if number[j] > number[j + 1]:
            # swap numbers
            temp = number[j]
            number[j] = number[j + 1]
            number[j + 1] = temp
print("sorted list: ")
print(number)            
