# question 3: safe function application

#function that computes x to the power of y
def power(x, y):
    return x ** y

#input list
pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]
results = []

#for loop & skipping any pair with a negative y
for x, y in pairs:
    if y < 0:
        continue
    results.append(power(x, y))

print(results)
