from pydantic import BaseModel


class DocumentQueryRequest(BaseModel):
    query: str