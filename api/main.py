from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pathlib import Path
from contextlib import asynccontextmanager
from dotenv import load_dotenv
import logging
from openai import OpenAI
import os

load_dotenv(override=True)

from api.routes.documents import router as documents_router
from api.container import ApplicationContainer

from rag.embeddings.openai import OpenAIEmbeddingModel
from rag.vector_stores.faiss import FAISSVectorStore
from rag.documents.in_memory_document_store import InMemoryDocumentStore

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code here
    data_path = "data"

    openai_client = OpenAI()

    embedding_model = OpenAIEmbeddingModel(
        client=openai_client,
        model="text-embedding-3-small",
    )

    vector_store = FAISSVectorStore(
        dimension=1536
    )

    document_store = InMemoryDocumentStore()

    index_path = Path(data_path) / "index.faiss"

    documents_path = Path(data_path) / "documents.json"

    if index_path.exists():
        vector_store.load(data_path)

    if documents_path.exists():
        document_store.load(data_path)

    container = ApplicationContainer(
        openai_client=openai_client,
        embedding_model=embedding_model,
        vector_store=vector_store,
        document_store=document_store,
    )
        
    app.state.container = container

    yield

    # Shutdown code here
cors_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173,http://localhost:5174",
    ).split(",")
]

app = FastAPI(
    lifespan=lifespan,
    title="RAG Framework Explorer API",
    description="Backend API for the RAG Framework Explorer project",
    version="1.0.0",
    contact={
        "name": "Jaume Falcó",
        "email": "jaumefalco93@gmail.com"
    }
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents_router)

@app.get("/")
def root():

    return {"message": "RAG Framework Explorer API"}

