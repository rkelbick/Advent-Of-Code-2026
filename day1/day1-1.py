file = open("data/data.txt", "r") # data file

counts: dict = {} # key: int, value:int
numbers = [] # vector of numbers

# populate numbers with data from file
for line in file:
    if line != '\n':
        numbers.append(int(line.strip()))
file.close()

# count occurances of each number
for num in numbers:
    counts[num] = counts.get(num, 0)+1

# sort based on maximum occuring values
sorted_counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)

print(sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0])
