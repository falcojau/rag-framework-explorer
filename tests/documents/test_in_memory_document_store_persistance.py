from rag.documents.document import Document
from rag.documents.in_memory_document_store import InMemoryDocumentStore


def test_in_memory_document_store_save_and_load_end_to_end(tmp_path):

    store = InMemoryDocumentStore()

    documents = [
        Document(
            id="doc-1",
            page_content="El contrato regula una colaboración.",
            metadata={"source": "contrato.pdf"},
        ),
        Document(
            id="doc-2",
            page_content="La cláusula tercera define las obligaciones.",
            metadata={"source": "contrato.pdf"},
        ),
    ]

    store.add(documents)

    persist_path = tmp_path / "document_store"
    store.save(persist_path)

    loaded_store = InMemoryDocumentStore()
    loaded_store.load(persist_path)

    loaded_document = loaded_store.get("doc-1")

    assert loaded_document is not None
    assert loaded_document.page_content == "El contrato regula una colaboración."
    assert loaded_document.metadata == {"source": "contrato.pdf"}

    loaded_documents = list(loaded_store.get_many(["doc-1", "doc-2"]))

    assert len(loaded_documents) == 2
    assert {document.id for document in loaded_documents} == {"doc-1", "doc-2"}

    loaded_store.delete(["doc-1"])

    assert loaded_store.get("doc-1") is None
    assert loaded_store.get("doc-2") is not None
