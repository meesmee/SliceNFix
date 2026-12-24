def load_scores():
    return [
        {"name": "Ali",    "class": "A", "score": 85},
        {"name": "Zeynep", "class": "B", "score": 92},
        {"name": "Mert",   "class": "A", "score": 78},
        {"name": "Elif",   "class": "C", "score": 64},
        {"name": "Can",    "class": "B", "score": 55},
        {"name": "Deniz",  "class": "A", "score": 90},
    ]

def passed_students(records, pass_mark):
    result = []
    for r in records:
        if r["score"] > pass_mark:
            result.append(r)
    return result

def group_by_class(records):
    groups = {}
    for r in records:
        groups.setdefault(r["class"], []).append(r["score"])
    return groups

def class_average(scores):
    total = sum(scores)
    return total / len(scores)

def report(records, classes):
    groups = group_by_class(records)
    for c in classes:
        scores = groups.get(c, [])
        avg = class_average(scores)
        print(f"Class {c}: average {avg:.1f}")

def main():
    records = load_scores()
    pass_mark = 70
    good = passed_students(records, pass_mark)
    report(good, ["A", "B", "C"])

main()