from typing import Any
from dataclasses import dataclass, field
from uuid import uuid4

@dataclass
class Document:
  page_content: str
  id: str = field(default_factory=lambda: str(uuid4()))  # Genera un UUID único si no se proporciona un id
  metadata: dict[str, Any] = field(default_factory=dict)    # Si no se proporciona metadata, se inicializa un diccionario vacío (habla del autor, página, origen, etc.)