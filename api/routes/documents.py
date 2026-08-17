from pathlib import Path
from shutil import copyfileobj
from tempfile import NamedTemporaryFile   # Necesitamos salvar temporalmente el archivo 

from fastapi import APIRouter, Depends, UploadFile, File

from api.dependencies import get_document_ingestion_service, get_document_query_service
from api.services.document_ingestion import DocumentIngestionService
from api.schemas.ingestion import IngestionResult
from api.schemas.execution import ExecutionReport
from api.schemas.query import DocumentQueryRequest
from api.services.document_query import  DocumentQueryService

router = APIRouter()

@router.post(
        "/documents",
        response_model=IngestionResult,
        )

def upload_document(
    file: UploadFile = File(...),
    service: DocumentIngestionService = Depends(
        get_document_ingestion_service
    ),
) -> IngestionResult:

  suffix = Path(file.filename or "").suffix  

  with NamedTemporaryFile(
    suffix=suffix,
    delete=True,
  ) as temp_file:
    
    copyfileobj(file.file, temp_file)
    temp_file.flush()  # Aseguramos que todos los datos se escriban en el archivo temporal

    return service.ingest(
      temp_file.name,
      file.filename or "unknown"
    )  # Pasamos la ruta del archivo temporal al servicio de ingesta

@router.post(
    "/documents/{document_id}/query",
    response_model=ExecutionReport,
)

def query_document(
    document_id: str,
    request: DocumentQueryRequest,
    service: DocumentQueryService = Depends(
        get_document_query_service
    ),
) -> ExecutionReport:

    return service.query(
        document_id=document_id,
        query=request.query,
    )