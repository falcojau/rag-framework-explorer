from abc import ABC, abstractmethod
from collections.abc import Iterable

from rag.documents.document import Document
from rag.embeddings.embedding import Embedding


class BaseEmbeddingModel(ABC):
    """Es el encargado de codificar/transformar el texto en vectores (representación numérica que pueda compararse matemáticamente)"""
    
    def __init__(
            self, 
            batch_size: int = 32
    ):

        if batch_size <= 0:
            raise ValueError("batch_size must be greater than zero.")
        self.batch_size = batch_size
      
    def embed(self, documents: Iterable[Document]) -> Iterable[Embedding]:
        """Genera un embedding para cada documento recibido"""

        for batch in self._create_batches(documents):
            vectors = self._embed_batch(batch)

            if len(batch) != len(vectors):
                raise ValueError(
                    "The embedding provider returned a different number "
                    "of vectors than documents."
                )

            for document, vector in zip(batch, vectors):
                yield Embedding(
                        document_id=document.id,
                        vector=vector,
                        model=self.model_name,
                        metadata=document.metadata.copy()
                )
                
    
    def _create_batches(
        self,
        documents: Iterable[Document],
    ) -> Iterable[list[Document]]:
        """
        Divide los documentos en lotes
        """
        batch: list[Document] = []

        for document in documents:
            batch.append(document)

            if len(batch) == self.batch_size:
                yield batch
                batch = []
        # Si quedan documentos que no completan un batch,
        # también deben procesarse.
        if batch:
            yield batch

    
    @abstractmethod
    def _embed_batch(
        self, 
        batch: list[Document]
    ) -> list[list[float]]:
        """
        Transforma un lote de documentos en un lote de vectores
        """
        ...
        

    @property
    @abstractmethod
    def model_name(self) -> str:    
        """
        Devuelve el nombre del modelo de embedding utilizado
        """
        ...