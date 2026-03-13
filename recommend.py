import json
import re
from collections import Counter


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def similarity(a, b):
    set_a = set(tokenize(a))
    set_b = set(tokenize(b))
    return len(set_a & set_b)


def recommend(query, grants):
    scores = []

    for grant in grants:
        score = similarity(query, grant["description"])
        scores.append((score, grant))

    scores.sort(reverse=True, key=lambda x: x[0])
    return [g for _, g in scores[:3]]


if __name__ == "__main__":
    with open("sample_grants.json") as f:
        grants = json.load(f)

    query = "projects improving healthcare services in poor communities"

    results = recommend(query, grants)

    print("Recommended Grants:")
    for r in results:
        print("-", r["title"])