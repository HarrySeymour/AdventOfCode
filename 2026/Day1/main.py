numbers = []

with open("data.txt","r") as f:
    for line in f.readlines():
        numbers.append(int(line))

counted_numbers = {}
for number in numbers:
    if number not in counted_numbers:
        counted_numbers[number] = 1
    else :
        counted_numbers[number] += 1

sorted_numbers = dict(sorted(counted_numbers.items(), key=lambda x: int(x[1]), reverse=True))
top_counts = list(sorted_numbers.keys())

greatest_sum = 1
for i in range(0, 3):
    greatest_sum *= top_counts[i]

print(greatest_sum)

lowest_sum = 1
for i in range(len(top_counts) - 3, len(top_counts)):
    lowest_sum *= top_counts[i]

print(lowest_sum)