# scores = [73, 73, 74]

# average = sum(scores) / len(scores)
# print(f"Average: {average:.2f}")

scores = []
for i in range(3):
    score = int(input("Score: "))
    scores.append(score)


average = sum(scores)  / len(scores)
print(f"Average: {average:.2f}")