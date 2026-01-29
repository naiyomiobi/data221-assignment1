#question 1: controlled multiplication loop
threshold = 100
product = 1
currentNumber = 1

while product <= threshold:
    product *= currentNumber
    currentNumber += 1

print("Final product:", product)
print("Number that caused it to exceed the threshold:", currentNumber - 1)
