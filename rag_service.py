
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RAGService:

    def __init__(self, chunk_size=1200, chunk_overlap=200):

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.chunks = []
        self.vectorizer = None
        self.chunk_vectors = None
        self.is_ready = False

    # Split PDF text into smaller chunks

    def create_chunks(self, pdf_text):

        if not pdf_text or not pdf_text.strip():
            return []

        text = pdf_text.strip()

        chunks = []

        start = 0
        text_length = len(text)

        while start < text_length:

            end = min(start + self.chunk_size, text_length)

            # Try to end at a paragraph or sentence boundary

            if end < text_length:

                boundary = text.rfind("\n", start, end)

                if boundary == -1 or boundary <= start + self.chunk_size // 2:
                    boundary = text.rfind(". ", start, end)

                if boundary > start + self.chunk_size // 2:
                    end = boundary + 1

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= text_length:
                break

            start = max(end - self.chunk_overlap, start + 1)

        return chunks

    # Build searchable TF-IDF index

    def build_index(self, pdf_text):

        self.clear()

        self.chunks = self.create_chunks(pdf_text)

        if not self.chunks:
            raise ValueError("No readable text available to build RAG index.")

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            max_features=50000,
            token_pattern=r"(?u)\b\w+\b"
        )

        try:

            self.chunk_vectors = self.vectorizer.fit_transform(
                self.chunks
            )

        except ValueError as error:

            self.clear()

            raise ValueError(
                "Could not create a searchable index from this PDF."
            ) from error

        self.is_ready = True

        return len(self.chunks)

    # Retrieve the most relevant PDF chunks

    def retrieve(self, query, top_k=4):

        if not self.is_ready:
            raise ValueError("RAG index is not ready. Upload a PDF first.")

        if not query or not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        similarities = cosine_similarity(
            query_vector,
            self.chunk_vectors
        ).flatten()

        ranked_indices = similarities.argsort()[::-1]

        results = []

        for index in ranked_indices[:top_k]:

            score = float(similarities[index])

            if score <= 0:
                continue

            results.append({
                "text": self.chunks[index],
                "score": score,
                "chunk_id": int(index)
            })

        return results

    # Clear the RAG index

    def clear(self):

        self.chunks = []
        self.vectorizer = None
        self.chunk_vectors = None
        self.is_ready = False
