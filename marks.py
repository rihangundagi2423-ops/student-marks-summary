marks = {
    "Ava": 88,
    "Ben": 76,
    "Chloe": 93,
    "Daniel": 81,
    "Ella": 67,
}

scores = marks.values()

print(f"Average mark: {sum(scores) / len(marks):.2f}")
print(f"Highest mark: {max(scores)}")
print(f"Lowest mark: {min(scores)}")
