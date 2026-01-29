#question 6: distribution analysis

def distributionAnalysis(numbers):
    result = {}
    totalCount = len(numbers)

    for value in sorted(set(numbers)):
        count = 0
        for num in numbers:
            if num <= value:
                count += 1
        result[value] = (count / totalCount) * 100

    return result


numbers = [3, 1, 2, 3, 4, 2]
print(distributionAnalysis(numbers))
