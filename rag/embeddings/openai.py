from rag.embeddings.base_embeddings import BaseEmbeddingModel
from rag.documents.document import Document

from openai import OpenAI

class OpenAIEmbeddingModel(BaseEmbeddingModel):

    def __init__(
        self,
        client: OpenAI,
        model: str,
        batch_size: int = 32
    ):
        super().__init__(batch_size)

        if client is None:
            raise ValueError("Client can not be None. Please provide an instance of OpenAI client.")

        self.client = client
        self.model = model

    def _embed_batch(self, batch: list[Document]) -> list[list[float]]:
        """
        Transforma un lote de documentos en un lote de vectores usando la API de OpenAI.
        """
        response = self.client.embeddings.create(
            model=self.model,
            input=[document.page_content for document in batch],
        )

        return [item.embedding for item in response.data]

    @property
    def model_name(self):
        """Devuelve el nombre del modelo de embedding utilizado"""
        return self.model
