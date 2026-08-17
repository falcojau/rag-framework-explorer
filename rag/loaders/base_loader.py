from abc import ABC, abstractmethod
from typing import Any

from rag.documents.document import Document

# The first contract of the framework is that all loaders must implement the BaseLoader interface.
# This ensures that any loader can be used interchangeably in the framework, as long as it adheres to this contract.
class BaseLoader(ABC):

    @abstractmethod
    def load(self, source: Any) -> list[Document]:
        """
        Load documents from a data source.
        """
        ...