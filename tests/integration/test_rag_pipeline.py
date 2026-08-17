from rag.documents.document import Document
from rag.documents.in_memory_document_store import InMemoryDocumentStore
from rag.embeddings.embedding import Embedding
from rag.vector_stores.in_memory_vector_store import InMemoryVectorStore
from rag.retrieval.simple_retriever import SimpleRetriever
from rag.pipeline.rag_pipeline import RAGPipeline
from rag.prompting.base_prompt import Prompt


class FakeEmbeddingModel:

    def embed(self, documents):

        return [
            Embedding(
                document_id=document.id,
                vector=[1.0, 0.0],
                model="test-model",
            )
            for document in documents
        ]


class FakePromptBuilder:

    def build(self, query, documents):

        return Prompt(
            text=f"Context: {documents[0].page_content}"
        )


class FakeLLM:

    def generate(self, prompt):

        return "Respuesta basada en el contexto."


def test_rag_pipeline_end_to_end():

    document = Document(
        id="doc-1",
        page_content="El contrato regula una colaboración.",
        metadata={"document_id": "document-1"},
    )

    document_store = InMemoryDocumentStore()
    document_store.add([document])

    embedding_model = FakeEmbeddingModel()

    embedding = Embedding(
        document_id=document.id,
        vector=[1.0, 0.0],
        model="test-model",
        metadata={"document_id": "document-1"},
    )

    vector_store = InMemoryVectorStore()
    vector_store.add([embedding])

    retriever = SimpleRetriever(
        embedding_model=embedding_model,
        vector_store=vector_store,
        document_store=document_store,
    )

    pipeline = RAGPipeline(
        llm=FakeLLM(),
        retriever=retriever,
        prompt_builder=FakePromptBuilder(),
    )

    result = pipeline.execute(
        query="¿Qué regula el contrato?",
        document_id="document-1",
    )

    assert result.answer == "Respuesta basada en el contexto."

    assert len(result.retrieved_documents) == 1

    assert (
        result.retrieved_documents[0].document.page_content
        == "El contrato regula una colaboración."
    )

    assert result.retrieved_documents[0].score > 0