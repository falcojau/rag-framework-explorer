from abc import ABC, abstractmethod
from collections.abc import Iterable

from rag.documents.document import Document
from rag.retrieval.retrieved_document import RetrievedDocument
from rag.vector_stores.base_vector_store import BaseVectorStore
from rag.embeddings.base_embeddings import BaseEmbeddingModel
from rag.documents.base_document_store import BaseDocumentStore

class BaseRetriever(ABC):
    """
    Interfaz para un retriever que utiliza un vector store para recuperar documentos relevantes.
    """
    def __init__(
            self,
            embedding_model: BaseEmbeddingModel,
            vector_store: BaseVectorStore,
            document_store: BaseDocumentStore,
    ):
        self.embedding_model = embedding_model
        self.vector_store = vector_store
        self.document_store = document_store

    @abstractmethod
    def retrieve(
        self,
        query: str,
        k: int = 5,  # Devuelve los 5 documentos más relevantes.
        document_id: str | None = None,
    ) -> Iterable[Document]:
        """
        Recupera los documentos más relevantes para una consulta.
        """
        ...

    @abstractmethod
    def retrieve_with_scores(
        self,
        query: str,
        k: int = 5,  # Devuelve los 5 documentos más relevantes.
        document_id: str | None = None,
    ) -> Iterable[RetrievedDocument]:
        """
        Recupera los documentos más relevantes para una consulta.
        """
        ...