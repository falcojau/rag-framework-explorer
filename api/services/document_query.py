from rag.pipeline.rag_pipeline import RAGPipeline

from api.schemas.execution import ExecutionReport, RetrievedChunk, ExecutionTimings

import time

class DocumentQueryService:
    """
    Coordina el proceso completo de consulta de un documento utilizando los componentes del framework.
    """
    def __init__(self, rag_pipeline: RAGPipeline):
        self.rag_pipeline = rag_pipeline

    def query(
            self, 
            document_id: str,
            query: str
              ) -> ExecutionReport:
        """
        Realiza una consulta a los documentos previamente ingeridos y devuelve la respuesta generada por el modelo.
        """
        start = time.perf_counter()

        result = self.rag_pipeline.execute(
            query=query,
            document_id=document_id
        ) 

        total_time_ms = (time.perf_counter() - start) * 1000

        return ExecutionReport(
            document_id=document_id,
            query=query,
            retrieved_chunks=[
                RetrievedChunk(
                    id=retrieved_document.document.id,
                    content=retrieved_document.document.page_content,
                    score=retrieved_document.score,
                    metadata=retrieved_document.document.metadata,
                )
                for retrieved_document in result.retrieved_documents
            ],
            prompt=result.prompt.text,
            answer=result.answer,
            timings=ExecutionTimings(
                retrieval_ms=result.timings.retrieval_ms,
                prompt_building_ms=result.timings.prompt_building_ms,
                generation_ms=result.timings.generation_ms,
                total_ms=result.timings.total_ms
            )
        )