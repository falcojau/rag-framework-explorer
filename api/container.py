from openai import OpenAI

from rag.embeddings.base_embeddings import BaseEmbeddingModel
from rag.vector_stores.base_vector_store import BaseVectorStore
from rag.documents.base_document_store import BaseDocumentStore

class ApplicationContainer:
    """
    Contenedor de dependencias compartidas para la aplicación.
    Es un objeto cuya misión es poseer componentes.
    """

    def __init__(
        self,
        openai_client: OpenAI,
        embedding_model: BaseEmbeddingModel,
        vector_store: BaseVectorStore,
        document_store: BaseDocumentStore,
    ) -> None:
        self.openai_client = openai_client
        self.embedding_model = embedding_model
        self.vector_store = vector_store
        self.document_store = document_store