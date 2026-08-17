from pathlib import Path
import time

from rag.loaders.base_loader import BaseLoader
from rag.chunking.base_chunker import BaseChunker
from rag.embeddings.base_embeddings import BaseEmbeddingModel
from rag.vector_stores.base_vector_store import BaseVectorStore
from rag.documents.base_document_store import BaseDocumentStore

from api.schemas.ingestion import IngestionResult

class DocumentIngestionService:
  """
  Coordina el proceso completo de ingesta de un documento utilizando los componentes del framework.
  """
  def __init__(
      self,
      loader: BaseLoader,
      chunker: BaseChunker,
      embedding_model: BaseEmbeddingModel,
      vector_store: BaseVectorStore,
      document_store: BaseDocumentStore,
      persistence_path: str | Path,
  ):

    self.loader = loader
    self.chunker = chunker
    self.embedding_model = embedding_model
    self.vector_store = vector_store
    self.document_store = document_store
    self.persistence_path = persistence_path



  def ingest(
      self,
      source: str,
      filename: str,
  ) -> IngestionResult:

    start_time = time.perf_counter()

    documents = list(self.loader.load(source))

    if not documents:
      raise ValueError(f"No documents were loaded.")

    for document in documents:
      document.metadata["filename"] = filename
      
    document_id = documents[0].metadata["document_id"]

    chunks = list(self.chunker.split(documents))

    embeddings = list(self.embedding_model.embed(chunks))

    self.vector_store.upsert(embeddings)
    self.document_store.add(chunks)
    self.vector_store.save(self.persistence_path)
    self.document_store.save(self.persistence_path)

    processing_time_ms = (
      time.perf_counter() - start_time
    ) * 1000  # Convert to milliseconds

    return IngestionResult(
      document_id=document_id,
      filename=document.metadata["filename"],
      chunks_created=len(chunks),
      processing_time_ms=processing_time_ms,
    )