# exercise_3_7.py

documents = [
    "car maintenance guide",
    "automobile repair manual",
    "bicycle safety rules"
]

semantic_scores = {
    "car maintenance guide": 0.6,
    "automobile repair manual": 0.9,
    "bicycle safety rules": 0.1
}

def keyword_score(doc):
    return 1 if "repair" in doc else 0

def hybrid_score(doc):
    return semantic_scores[doc] + keyword_score(doc)

# ✅ Rank documents
documents.sort(key=lambda d: hybrid_score(d), reverse=True)

print(documents)