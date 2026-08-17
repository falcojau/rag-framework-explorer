from pydantic import BaseModel

"contiene la representación que la API necesita."

class RetrievedChunk(BaseModel):
    id: str
    content: str
    score: float
    metadata: dict


class ExecutionTimings(BaseModel):
    retrieval_ms: float
    prompt_building_ms: float
    generation_ms: float
    total_ms: float


class ExecutionReport(BaseModel):
    document_id: str
    query: str
    retrieved_chunks: list[RetrievedChunk]
    prompt: str
    answer: str
    timings: ExecutionTimings