"""TF-IDF retriever over the corpus (a lightweight stand-in for a
vector-search datastore)."""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

from corpus import CORPUS


class Retriever:
    def __init__(self, corpus=CORPUS):
        self.corpus = corpus
        self.vectorizer = TfidfVectorizer(stop_words="english")
        texts = [f"{d['title']}. {d['text']}" for d in corpus]
        self.matrix = self.vectorizer.fit_transform(texts)

    def retrieve(self, query, k=3):
        """Return the top-k documents as (doc, cosine_score) pairs."""
        qv = self.vectorizer.transform([query])
        scores = linear_kernel(qv, self.matrix).ravel()
        order = scores.argsort()[::-1][:k]
        return [(self.corpus[i], float(scores[i])) for i in order]
