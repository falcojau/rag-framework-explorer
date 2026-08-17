from abc import ABC, abstractmethod
from collections.abc import Iterable
from pathlib import Path

from rag.embeddings.embedding import Embedding
from rag.vector_stores.search_result import SearchResult

class BaseVectorStore(ABC):
    """
    Interfaz para un vector store que almacena embeddings y permite búsquedas de similitud.
    """
    @abstractmethod
    def add(self, embeddings: Iterable[Embedding]) -> None:
        """
        Almacena nuevos embeddings. El Vector Store construye su índice interno.
        """
        ...

    @abstractmethod
    def search(
        self,
        query_vector: list[float],
        k: int = 5,   # Nos devuelve los 5 más parecidos.
        document_id: str | None = None
    ) ->  list[SearchResult]:
        """
        Devuelve los k embeddings más similares.
        """
        ...

    @abstractmethod
    def upsert(self, embeddings: Iterable[Embedding]) -> None:
        """
        Actualiza los embeddings existentes o los añade si no existen. Update + Insert = Upsert 
        """
        ...

    @abstractmethod
    def delete(
        self,
        document_ids: Iterable[str],
    ) -> None:
        """
        Elimina los embeddings asociados a uno o varios documentos.
        """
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