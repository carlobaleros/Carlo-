# Ask the user to enter 5 quiz scores
scores = []

for i in range(5):
    score = float(input("Enter quiz score: "))
    scores.append(score)

# Sort the scores
scores.sort()

# Display the results
print("\nSorted Scores:", scores)
print("Highest Score:", scores[-1])
print("Lowest Score:", scores[0])

# Calculate the average
average = sum(scores) / len(scores)
print("Average Score:", round(average, 1))