# exercise_3_6.py
from sklearn.metrics.pairwise import cosine_similarity

documents = {
    "doc1": [1, 2, 1],
    "doc2": [0, 1, 1],
    "doc3": [2, 2, 2]
}

query = [[1, 1, 1]]

scores = {}

# ✅ Compute similarity
for name, vector in documents.items():
    score = cosine_similarity([vector], query)[0][0]
    scores[name] = score

# ✅ Sort results
scores = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))

print(scores)