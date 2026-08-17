from api.services.document_ingestion import DocumentIngestionService
from api.services.document_query import DocumentQueryService
from api.container import ApplicationContainer

from rag.loaders.pdf import PDFLoader
from rag.chunking.recursive import RecursiveCharacterChunker
from rag.retrieval.simple_retriever import SimpleRetriever
from rag.prompting.simple_prompt_builder import SimplePromptBuilder
from rag.llm.openai import OpenAILLM
from rag.pipeline.rag_pipeline import RAGPipeline

from fastapi import Request


def get_document_ingestion_service(request: Request):
    """
    Construir las dependencias que necesitan nuestros endpoints utilizando los recursos compartidos de la aplicación
    """

    container = request.app.state.container

    return DocumentIngestionService(
        loader=PDFLoader(),
        chunker=RecursiveCharacterChunker(),
        embedding_model=container.embedding_model,
        vector_store=container.vector_store,
        document_store=container.document_store,
        persistence_path="data",
    )

def get_document_query_service(request: Request) -> DocumentQueryService:

    container = request.app.state.container

    retriever = SimpleRetriever(
        embedding_model=container.embedding_model,
        vector_store=container.vector_store,
        document_store=container.document_store
    )

    prompt_builder = SimplePromptBuilder()

    llm = OpenAILLM(
        client=container.openai_client,
        model="gpt-4o-mini",
        temperature=0.0,
    )

    rag_pipeline = RAGPipeline(
        llm=llm,
        retriever=retriever,
        prompt_builder=prompt_builder
    )

    return DocumentQueryService(
        rag_pipeline=rag_pipeline
    )