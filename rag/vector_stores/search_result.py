from dataclasses import dataclass

@dataclass
class SearchResult:
    """
    Representa el resultado de una búsqueda en un vector store, 
    incluyendo el ID del documento y la puntuación de similitud.
    """
    document_id: str
    score: float