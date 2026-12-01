import functools

content = open("2026/inputs/1_1.txt")  # path from root

# count unique numbers and sort them by their frequency
numbers = [int(line.strip()) for line in content.readlines()]
print("Unique numbers sorted by frequency:")
frequency = {}
for number in numbers:
    if number in frequency:
        frequency[number] += 1
    else:
        frequency[number] = 1
# print top 3
top_3 = sorted(frequency.items(), key=lambda x: x[1], reverse=True)[:3]
print(top_3)
tempresult = 1
result = functools.reduce(lambda x, y: x * y, [x[0] for x in top_3])
print(result)
