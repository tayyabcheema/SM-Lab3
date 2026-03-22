# exercise_3_2.py

def semantic_search_api(request):
    documents = [
        {"text": "machine learning basics", "score": 0.91},
        {"text": "deep learning models", "score": 0.82},
        {"text": "statistics introduction", "score": 0.25},
    ]

    # ✅ Validate input
    if "query" not in request:
        return {"error": "Missing query"}

    top_k = request.get("top_k", 1)
    if not (1 <= top_k <= 10):
        return {"error": "top_k must be between 1 and 10"}

    min_score = request.get("min_score", 0)

    # ✅ Filter
    filtered = [d for d in documents if d["score"] >= min_score]

    # ✅ Sort descending
    filtered.sort(key=lambda x: x["score"], reverse=True)

    # ✅ Return top_k
    return filtered[:top_k]


req = {"query": "machine learning", "top_k": 2, "min_score": 0.5}
print(semantic_search_api(req))