from rag.documents.document import Document
from rag.embeddings.embedding import Embedding
from rag.retrieval.simple_retriever import SimpleRetriever


class FakeEmbeddingModel:

    def embed(self, documents):

        return [
            Embedding(
                document_id="query",
                vector=[1.0, 0.0],
                model="test-model",
            )
        ]


class FakeVectorStore:

    def search(self, query_vector, k=5, document_id=None):

        return [
            type(
                "SearchResult",
                (),
                {
                    "document_id": "doc-1",
                    "score": 0.95,
                },
            )()
        ]


class FakeDocumentStore:

    def get(self, document_id):

        return Document(
            id=document_id,
            page_content="Contenido relevante",
        )


def test_retriever_returns_relevant_document():

    retriever = SimpleRetriever(
        embedding_model=FakeEmbeddingModel(),
        vector_store=FakeVectorStore(),
        document_store=FakeDocumentStore(),
    )

    results = retriever.retrieve_with_scores(
        query="Pregunta de prueba",
        k=1,
    )

    assert len(results) == 1
    assert results[0].document.id == "doc-1"
    assert results[0].score == 0.95