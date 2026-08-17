from pathlib import Path
from pypdf import PdfReader
from uuid import uuid4

from rag.documents.document import Document
from rag.loaders.base_loader import BaseLoader

class PDFLoader(BaseLoader):

  def load(self, source:str) -> list[Document]:
    reader = PdfReader(source)

    documents = []

    document_id = str(uuid4())  # Genera un ID único para el documento

    for page_number, page in enumerate(reader.pages):

      text = page.extract_text() or ""

      documents.append(Document(
        page_content=text,
        metadata={
          "document_id": document_id,
          "source": source,
          "filename": Path(source).name,
          "page_number": page_number + 1
        }
      ))

    return documents