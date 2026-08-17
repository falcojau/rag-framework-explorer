from dataclasses import dataclass

from rag.prompting.base_prompt import Prompt
from rag.retrieval.retrieved_document import RetrievedDocument

@dataclass
class PipelineTimings:
    retrieval_ms: float
    prompt_building_ms: float
    generation_ms: float
    total_ms: float

@dataclass
class PipelineResult:     # Contiene el resultado de la ejecución
    retrieved_documents: list[RetrievedDocument]
    prompt: Prompt
    answer: str
    timings: PipelineTimings
