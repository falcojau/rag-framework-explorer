from rag.llm.base_llm import BaseLLM
from rag.retrieval.retrieval_base import BaseRetriever
from rag.retrieval.retrieved_document import RetrievedDocument
from rag.prompting.prompt_builder import BasePromptBuilder
from rag.pipeline.pipeline_result import PipelineResult, PipelineTimings

import time

class RAGPipeline:

    def __init__(
        self,
        llm: BaseLLM,
        retriever: BaseRetriever,
        prompt_builder: BasePromptBuilder,
    ):
        
        if llm is None:
            raise ValueError("LLM can not be None.")
        if retriever is None:
            raise ValueError("Retriever can not be None.")
        if prompt_builder is None:
            raise ValueError("PromptBuilder can not be None.")
        
        self.llm = llm
        self.retriever = retriever
        self.prompt_builder = prompt_builder

    def run(
            self,
            query: str,
            document_id: str | None = None,
    ) -> str:
        return self.execute(
            query=query,
            document_id=document_id,
        ).answer

    def execute(
            self, 
            query: str,
            document_id: str | None = None,
    ) -> PipelineResult:

        total_start = time.perf_counter()

        retrieval_start = time.perf_counter()
        
        retrieved_documents = list(
            self.retriever.retrieve_with_scores(
                query=query,
                document_id=document_id
            )
        )

        retrieval_ms = (
            time.perf_counter() - retrieval_start
        ) * 1000

        prompt_start = time.perf_counter()

        documents = [
            retrieved_document.document
            for retrieved_document in retrieved_documents
        ]

        prompt = self.prompt_builder.build(
            query=query,
            documents=documents
        )

        prompt_building_ms = (
            time.perf_counter() - prompt_start
        ) * 1000

        generation_start = time.perf_counter()

        answer = self.llm.generate(prompt)

        generation_ms = (
            time.perf_counter() - generation_start
        ) * 1000

        total_ms = (
            time.perf_counter() - total_start
        ) * 1000

        return PipelineResult(
            retrieved_documents=retrieved_documents,
            prompt=prompt,
            answer=answer,
            timings=PipelineTimings(
                retrieval_ms=retrieval_ms,
                prompt_building_ms=prompt_building_ms,
                generation_ms=generation_ms,
                total_ms=total_ms,
            )
        )