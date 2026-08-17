import faiss
import json
import numpy as np
from collections.abc import Iterable
from pathlib import Path

from rag.embeddings.embedding import Embedding
from rag.vector_stores.base_vector_store import BaseVectorStore
from rag.vector_stores.search_result import SearchResult


class FAISSVectorStore(BaseVectorStore):

    def __init__(
            self,
            dimension: int,
    ):
        if dimension <= 0:
            raise ValueError("Dimension must be greater than zero.")

        self._dimension = dimension
        self._index = faiss.IndexFlatIP(dimension)
        self._id_mapping: dict[int, str] = {}
        self._embeddings: dict[str, Embedding] = {}


    def add(self, embeddings: Iterable[Embedding]) -> None:
        embeddings = list(embeddings)

        if not embeddings:
            return

        vectors = np.array(
            [embedding.vector for embedding in embeddings],
            dtype="float32",
        )

        if vectors.shape[1] != self._dimension:
            raise ValueError("Embedding dimension does not match index dimension.")

        faiss.normalize_L2(vectors)

        start_index = self._index.ntotal

        self._index.add(vectors)

        for offset, embedding in enumerate(embeddings):
            self._id_mapping[start_index + offset] = embedding.document_id
            self._embeddings[embedding.document_id] = embedding

    def search(
        self,
        query_vector: list[float],
        k: int = 5,
        document_id: str | None = None,
    ) -> list[SearchResult]:

        if k <= 0:
            raise ValueError("k must be greater than zero.")

        query = np.array(
            [query_vector],
            dtype="float32",
        )

        if query.shape[1] != self._dimension:
            raise ValueError("Query dimension does not match index dimension.")

        if self._index.ntotal == 0:
            return []

        faiss.normalize_L2(query)

        search_k = self._index.ntotal if document_id is not None else k

        scores, indices = self._index.search(
            query,
            search_k,
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            result_document_id = self._id_mapping[index]

            embedding = self._embeddings[result_document_id]

            if (
                document_id is not None
                and embedding.metadata.get("document_id") != document_id
            ):
                continue

            results.append(
                SearchResult(
                    document_id=result_document_id,
                    score=float(score),
                )
            )

        results.sort(
            key=lambda result: result.score,
            reverse=True,
        )

        return results[:k]

    def delete(
        self,
        document_ids: Iterable[str],
    ) -> None:

        document_ids = set(document_ids)

        if not document_ids:
            return

        for document_id in document_ids:
            self._embeddings.pop(document_id, None)

        self._rebuild_index()

    def _rebuild_index(self) -> None:

        self._index = faiss.IndexFlatIP(self._dimension)
        self._id_mapping = {}

        if not self._embeddings:
            return

        embeddings = list(self._embeddings.values())

        vectors = np.array(
            [embedding.vector for embedding in embeddings],
            dtype="float32",
        )

        faiss.normalize_L2(vectors)

        self._index.add(vectors)

        for index, embedding in enumerate(embeddings):
            self._id_mapping[index] = embedding.document_id

    def upsert(
        self,
        embeddings: Iterable[Embedding],
    ) -> None:

        embeddings = list(embeddings)

        if not embeddings:
            return

        for embedding in embeddings:
            if len(embedding.vector) != self._dimension:
                raise ValueError(
                    "Embedding dimension does not match index dimension."
                )

            self._embeddings[embedding.document_id] = embedding

        self._rebuild_index()

    def save(self, path: str | Path) -> None:
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        index_path = path / "index.faiss"
        embeddings_path = path / "embeddings.json"

        faiss.write_index(self._index, str(index_path))         # Guarda el índice FAISS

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
            json.dump(              # Guarda nuestros Embedding
                embeddings_data,
                file,
                ensure_ascii=False,
                indent=2,
            )

    def load(self, path: str | Path) -> None:
        path = Path(path)

        index_path = path / "index.faiss"
        embeddings_path = path / "embeddings.json"

        if not index_path.exists():
            raise FileNotFoundError(
                f"FAISS index not found: {index_path}"
            )

        if not embeddings_path.exists():
            raise FileNotFoundError(
                f"Embeddings file not found: {embeddings_path}"
            )

        self._index = faiss.read_index(str(index_path))             # Recuperamos FAISS

        with embeddings_path.open("r", encoding="utf-8") as file:
            embeddings_data = json.load(file)

        self._embeddings = {}

        for document_id, data in embeddings_data.items():
            embedding = Embedding(
                document_id=data["document_id"],
                vector=data["vector"],
                model=data["model"],
                id=data["id"],
                metadata=data["metadata"],
            )

            self._embeddings[document_id] = embedding

        self._id_mapping = {            
            index: embedding.document_id
            for index, embedding in enumerate(self._embeddings.values())
        }