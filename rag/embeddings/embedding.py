"Necesitamos un componente que represente el texto en vectores"
"Si le damos '''El Barça juega en el Camp Nou''' nos devolverá = [0.12, -0.45, 0.83, ...]"
from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

@dataclass
class Embedding:    # Domain Entity (no Value Object): Colección de objetos que representan exactamente eso

    document_id: str    # A qué documento pertenece el embedding
    vector: list[float]
    model: str
    id: str = field(default_factory=lambda: str(uuid4()))    # Puedes almacenar varias versiones, compararlas, auditarlas o regenerarlas sin sobrescribir las anteriores
    metadata: dict[str, Any] = field(default_factory=dict) # Habla del proveedor, fecha creación, versión, etc.
