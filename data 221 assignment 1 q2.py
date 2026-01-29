# question 2: nested dictionary from strings

def stringInfo(strings):
    result = {}

    for word in strings:
        lengthOfWord = len(word)

        if lengthOfWord % 2 == 0:
            parity = "even"
        else:
            parity = "odd"

        result[word] = {
            "length": lengthOfWord,
            "parity": parity
        }

    return result


words = ["data", "science"]
print(stringInfo(words))
