from abc import ABC, abstractmethod
from pathlib import Path
from collections.abc import Iterable

from rag.documents.document import Document

class BaseDocumentStore(ABC):

    @abstractmethod
    def add(
        self,
        documents: Iterable[Document],
    ) -> None:
        ...

    @abstractmethod
    def get(
        self,
        document_id: str,
    ) -> Document | None:
        ...

    @abstractmethod
    def get_many(
        self,
        document_ids: Iterable[str],
    ) -> Iterable[Document]:
        ...

    @abstractmethod
    def delete(
        self,
        document_ids: Iterable[str],
    ) -> None:
        ...

    @abstractmethod
    def save(
        self, 
        path: str | Path
    ) -> None:
        ...

    @abstractmethod
    def load(
        self, 
        path: str | Path
    ) -> None:
        ...