from typing import Any
from rag.documents.document import Document
from rag.loaders.base_loader import BaseLoader

class MemoryLoader(BaseLoader):

  def load(self, source: list[str]) -> list[Document]:
    return [Document(page_content=content) for content in source]

