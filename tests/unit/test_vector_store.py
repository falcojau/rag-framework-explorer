from rag.embeddings.embedding import Embedding
from rag.vector_stores.faiss import FAISSVectorStore
from rag.vector_stores.in_memory_vector_store import InMemoryVectorStore


def test_vector_store_returns_most_similar_embedding():

    store = FAISSVectorStore(dimension=2)

    embeddings = [
        Embedding(
            document_id="doc-1",
            vector=[1.0, 0.0],
            model="test-model",
        ),
        Embedding(
            document_id="doc-2",
            vector=[0.0, 1.0],
            model="test-model",
        ),
    ]

    store.add(embeddings)

    results = store.search(
        query_vector=[1.0, 0.0],
        k=1,
    )

    assert len(results) == 1
    assert results[0].document_id == "doc-1"

def test_vector_store_filters_by_document_id():

    store = InMemoryVectorStore()

    embeddings = [
        Embedding(
            document_id="chunk-1",
            vector=[1.0, 0.0],
            model="test-model",
            metadata={"document_id": "doc-1"},
        ),
        Embedding(
            document_id="chunk-2",
            vector=[0.9, 0.1],
            model="test-model",
            metadata={"document_id": "doc-1"},
        ),
        Embedding(
            document_id="chunk-3",
            vector=[1.0, 0.0],
            model="test-model",
            metadata={"document_id": "doc-2"},
        ),
    ]

    store.add(embeddings)

    results = store.search(
        query_vector=[1.0, 0.0],
        k=5,
        document_id="doc-1",
    )

    assert len(results) == 2

    assert all(
        result.document_id in {"chunk-1", "chunk-2"}
        for result in results
    )