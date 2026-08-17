from rag.documents.document import Document
from rag.documents.in_memory_document_store import InMemoryDocumentStore


def test_document_store_persists_and_restores(tmp_path):
    document = Document(
        page_content="Este es un documento de prueba.",
        metadata={
            "filename": "test.pdf",
            "page_number": 1,
            "document_id": "document-123",
        },
        id="chunk-123",
    )

    store = InMemoryDocumentStore()

    store.add([document])
    store.save(tmp_path)

    restored_store = InMemoryDocumentStore()
    restored_store.load(tmp_path)

    restored_document = restored_store.get("chunk-123")

    assert restored_document == document