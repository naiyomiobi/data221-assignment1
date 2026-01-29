#question 4: sorted search with conditions

from random import random

values = [random() for i in range(20)]
x = random()

#my logic =>
values.sort()

indices = []

for index in range(len(values)):
    if values[index] >= x:
        indices.append(index)

print("Sorted values:", values)
print("x:", x)

if indices:
    print("First index where value >= x:", indices[0])
else:
    print("No value is greater than or equal to x")
