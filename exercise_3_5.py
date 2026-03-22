# exercise_3_5.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "machine learning algorithms",
    "artificial intelligence systems",
    "deep neural networks",
    "neural network models"
]

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)

# ✅ Similarity matrix
similarity_matrix = cosine_similarity(vectors)

print("Similarity Matrix:")
print(similarity_matrix)

# ✅ Find most similar pair
max_score = 0
pair = (None, None)

for i in range(len(documents)):
    for j in range(i+1, len(documents)):
        if similarity_matrix[i][j] > max_score:
            max_score = similarity_matrix[i][j]
            pair = (documents[i], documents[j])

print("Most similar pair:", pair)
print("Score:", max_score)