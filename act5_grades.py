grades = []

for i in range(5):
    score = float(input(f"Enter quiz score {i + 1}: "))
    grades.append(score)


grades.sort()


highest = grades[-1]
lowest = grades[0]
average = sum(grades) / len(grades)

print("\nSorted Grades:", grades)
print("Highest Score:", highest)
print("Lowest Score:", lowest)
print("Average Score:", round(average, 1))
