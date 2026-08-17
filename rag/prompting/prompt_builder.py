from abc import ABC, abstractmethod
from collections.abc import Iterable
from rag.documents.document import Document
from rag.prompting.base_prompt import Prompt

class BasePromptBuilder(ABC):
    @abstractmethod
    def build(
        self,
        query: str,
        documents: Iterable[Document],
    ) -> Prompt:
        """
        Construye un prompt a partir de una consulta y los documentos recuperados.
        """
        ...