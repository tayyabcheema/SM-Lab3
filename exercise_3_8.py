# exercise_3_8.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "machine learning",
    "artificial intelligence",
    "data science",
    "neural networks"
]

query = "AI systems"

vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])

scores = cosine_similarity(query_vector, doc_vectors)[0]

# ✅ Build (doc, score)
results = list(zip(documents, scores))

# ✅ Filter
results = [r for r in results if r[1] > 0.1]

# ✅ Sort
results.sort(key=lambda x: x[1], reverse=True)

# ✅ Top 3
print(results[:3])