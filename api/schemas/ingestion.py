from pydantic import BaseModel


class IngestionResult(BaseModel):
    document_id: str
    filename: str
    chunks_created: int
    processing_time_ms: float