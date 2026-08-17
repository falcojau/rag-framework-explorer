import random

import pytest

from rag.embeddings.embedding import Embedding
from rag.vector_stores.faiss import FAISSVectorStore


@pytest.fixture
def embeddings():
    random.seed(42)

    return [
        Embedding(
            document_id=f"chunk-{index}",
            vector=[random.random() for _ in range(1536)],
            model="test-model",
            metadata={"document_id": f"doc-{index}"},
        )
        for index in range(5)
    ]


def test_faiss_store_persists_and_restores(tmp_path, embeddings):
    store = FAISSVectorStore(dimension=1536)

    store.upsert(embeddings)

    original_results = store.search(
        query_vector=embeddings[0].vector,
        k=3,
    )

    store.save(tmp_path)

    restored_store = FAISSVectorStore(dimension=1536)
    restored_store.load(tmp_path)

    restored_results = restored_store.search(
        query_vector=embeddings[0].vector,
        k=3,
    )

    assert restored_results == original_results