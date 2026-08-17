import json
from pathlib import Path

from collections.abc import Iterable

from rag.documents.base_document_store import BaseDocumentStore
from rag.documents.document import Document

class InMemoryDocumentStore(BaseDocumentStore):

    def __init__(self):
        self._documents: dict[str, Document] = {}

    def add(self, documents: Iterable[Document]) -> None:
        for document in documents:
            self._documents[document.id] = document

    def delete(self, document_ids: Iterable[str]) -> None:
        for document_id in document_ids:
            self._documents.pop(document_id, None)

    def get(self, document_id: str) -> Document | None:
        return self._documents.get(document_id, None)

    def get_many(self, document_ids: Iterable[str]) -> Iterable[Document]:
        return [
            self._documents[document_id]
            for document_id in document_ids
            if document_id in self._documents
        ]

    def save(self, path: str | Path) -> None:
        """
        Convierte nuestros Document en datos JSON serializables
        """
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        documents_path = path / "documents.json"

        documents_data = {
            document_id: {
                "page_content": document.page_content,
                "metadata": document.metadata,
                "id": document.id,
            }
            for document_id, document in self._documents.items()
        }

        with documents_path.open("w", encoding="utf-8") as file:
            json.dump(
                documents_data,
                file,
                ensure_ascii=False,
                indent=2,
            )

    def load(self, path: str | Path) -> None:
        path = Path(path)

        documents_path = path / "documents.json"

        if not documents_path.exists():
            raise FileNotFoundError(
                f"Documents file not found: {documents_path}"
            )

        with documents_path.open("r", encoding="utf-8") as file:
            documents_data = json.load(file)

        self._documents = {}

        for document_id, data in documents_data.items():
            document = Document(
                page_content=data["page_content"],
                metadata=data["metadata"],
                id=data["id"],
            )

            self._documents[document_id] = document