from dataclasses import dataclass

from rag.documents.document import Document


@dataclass
class RetrievedDocument:
    document: Document
    score: float