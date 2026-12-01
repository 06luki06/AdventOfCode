import functools

content = open("2026/inputs/1_1.txt")  # path from root
numbers = [int(line.strip()) for line in content.readlines()]


def get_top_n_frequent_numbers(numbers, n=3, reverse=True):
    frequency = {}
    for number in numbers:
        if number in frequency:
            frequency[number] += 1
        else:
            frequency[number] = 1
    return sorted(frequency.items(), key=lambda x: x[1], reverse=reverse)[:n]


def reduce_multiply(numbers):
    return functools.reduce(lambda x, y: x * y, numbers)


top_3 = get_top_n_frequent_numbers(numbers, n=3, reverse=True)
print(top_3)
tempresult = 1
result = reduce_multiply([x[0] for x in top_3])
print(result)

least_3 = get_top_n_frequent_numbers(numbers, n=3, reverse=False)
print("Unique numbers sorted by least frequency:")
print(least_3)
tempresult = 1
result = reduce_multiply([x[0] for x in least_3])
print(result)
