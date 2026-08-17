from rag.chunking.recursive import RecursiveCharacterChunker
from rag.documents.document import Document


def test_chunker_creates_chunks():

    document = Document(
        page_content="A" * 1000
    )

    chunker = RecursiveCharacterChunker(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks = chunker.split([document])

    assert len(chunks) > 1