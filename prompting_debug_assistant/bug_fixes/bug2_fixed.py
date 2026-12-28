def average_score(students):
    """Return the average score of all students."""
    if not students:
        return 0
    total = 0
    for student in students:
        total += student["score"]
    return total / len(students)


if __name__ == "__main__":
    group = [{"name": "Ali", "score": 80}, {"name": "Leyla", "score": 90}]
    print(average_score(group))
    print(average_score([]))
