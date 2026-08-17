from abc import ABC, abstractmethod
from collections.abc import Iterable
from rag.documents.document import Document

class BaseChunker(ABC):

  @abstractmethod
  def split(self, documents: Iterable[Document]) -> Iterable[Document]:
    """Split documents into smaller documents (chunks)"""
    ...      # Valida y coordina el algoritmo común.