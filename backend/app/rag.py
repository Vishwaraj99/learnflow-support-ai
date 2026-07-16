import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).resolve().parent.parent
FAQ_PATH = BASE_DIR / "knowledge_base" / "faq.json"

with open(FAQ_PATH, "r", encoding="utf-8") as f:
    faqs = json.load(f)

documents = [
    f"{faq['question']} {faq['answer']}"
    for faq in faqs
]

vectorizer = TfidfVectorizer()

document_vectors = vectorizer.fit_transform(documents)


def search_knowledge_base(query, top_k=3):

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(
        query_vector,
        document_vectors
    )[0]

    ranked = similarities.argsort()[::-1]

    results = []

    for idx in ranked[:top_k]:

        if similarities[idx] > 0.15:

            results.append(faqs[idx])

    return results