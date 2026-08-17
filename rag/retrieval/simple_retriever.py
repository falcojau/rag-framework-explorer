from collections.abc import Iterable

from rag.documents.document import Document
from rag.retrieval.retrieval_base import BaseRetriever
from rag.retrieval.retrieved_document import RetrievedDocument

import logging

logger = logging.getLogger(__name__)


class SimpleRetriever(BaseRetriever):
    """
    Retriever basado en embeddings y búsqueda vectorial.

    Convierte la consulta en un embedding, busca los documentos
    más similares en el vector store y recupera los documentos
    correspondientes desde el document store.
    """

    def _retrieve(
        self,
        query: str,
        k: int = 5,
        document_id: str | None = None,
    ) -> list[RetrievedDocument]:

        if not query.strip():
            raise ValueError("Query cannot be empty.")

        if k <= 0:
            raise ValueError("k must be greater than zero. ")

        query_document = Document(
            page_content=query
        )

        query_embedding = next(
            iter(
                self.embedding_model.embed(
                    [query_document]
                )
            )
        )

        logger.info(
            "Starting retrieval | k=%s | document_id=%s",
            k,
            document_id,
        )

        results = self.vector_store.search(
            query_vector=query_embedding.vector,
            k=k,
            document_id=document_id,
        )

        logger.info(
            "Vector search completed | results=%s",
            len(results),
        )

        retrieved_documents = []

        for result in results:

            document = self.document_store.get(
                result.document_id
            )

            if document is not None:
                retrieved_documents.append(
                    RetrievedDocument(
                        document=document,
                        score=result.score
                    )
                )

        logger.info(
            "Retrieval completed | retrieved_documents=%s",
            len(retrieved_documents),
        )

        return retrieved_documents

    def retrieve(
        self,
        query: str,
        k: int = 5,
        document_id: str | None = None
    ) -> Iterable[Document]:

        results = self._retrieve(
            query=query,
            k=k,
        )

        return [
            result.document
            for result in results
        ]

    def retrieve_with_scores(
        self,
        query: str,
        k: int = 5,
        document_id: str | None = None,
    ) -> Iterable[RetrievedDocument]:

        return self._retrieve(
            query=query,
            k=k,
            document_id=document_id
        )