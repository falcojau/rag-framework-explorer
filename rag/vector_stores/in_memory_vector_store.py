import json
from pathlib import Path

from rag.vector_stores.base_vector_store import BaseVectorStore
from rag.embeddings.embedding import Embedding
from rag.vector_stores.search_result import SearchResult
from sklearn.metrics.pairwise import cosine_similarity
from collections.abc import Iterable

class InMemoryVectorStore(BaseVectorStore):

    def __init__(self):
        self._embeddings: dict[str, Embedding] = {}

    def add(self, embeddings: Iterable[Embedding]) -> None:
        for embedding in embeddings:
            self._embeddings[embedding.document_id] = embedding

    def upsert(self, embeddings: Iterable[Embedding]) -> None:
        self.add(embeddings)

    def delete(self, document_ids: Iterable[str]) -> None:
        for document_id in document_ids:
            self._embeddings.pop(document_id, None)

    def search(
        self,
        query_vector: list[float],
        k: int = 5,
        document_id: str | None = None,
    ) -> list[SearchResult]:

        results = []

        for index, embedding in enumerate(self._embeddings.values()):
            if (
                document_id is not None 
                and embedding.metadata.get("document_id") != document_id
            ):
                continue

            score = cosine_similarity(
                [query_vector],
                [embedding.vector],
            )[0][0]

            results.append(
                SearchResult(
                    document_id=embedding.document_id,
                    score=score,
                )
            )

        results.sort(
            key=lambda result: result.score,
            reverse=True,
        )

        final_results = results[:k]

        return final_results

    def save(self, path: str | Path) -> None:
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        embeddings_path = path / "embeddings.json"

        embeddings_data = {
            document_id: {
                "document_id": embedding.document_id,
                "vector": embedding.vector,
                "model": embedding.model,
                "id": embedding.id,
                "metadata": embedding.metadata,
            }
            for document_id, embedding in self._embeddings.items()
        }

        with embeddings_path.open("w", encoding="utf-8") as file:
            json.dump(
                embeddings_data,
                file,
                ensure_ascii=False,
                indent=2,
            )

    def load(self, path: str | Path) -> None:
        path = Path(path)

        embeddings_path = path / "embeddings.json"

        if not embeddings_path.exists():
            raise FileNotFoundError(
                f"Embeddings file not found: {embeddings_path}"
            )

        with embeddings_path.open("r", encoding="utf-8") as file:
            embeddings_data = json.load(file)

        self._embeddings = {
            document_id: Embedding(
                document_id=data["document_id"],
                vector=data["vector"],
                model=data["model"],
                id=data["id"],
                metadata=data["metadata"],
            )
            for document_id, data in embeddings_data.items()
        }