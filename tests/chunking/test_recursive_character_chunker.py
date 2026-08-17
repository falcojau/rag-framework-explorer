from rag.chunking.recursive import RecursiveCharacterChunker
from rag.documents.document import Document


def test_recursive_character_chunker():

    text = """
    El presente contrato tiene por objeto regular la colaboración entre MACSON y EL COLABORADOR.
    El colaborador se compromete a participar en la producción de contenido.
    MACSON proporcionará las prendas necesarias para la realización del shooting.
    """

    document = Document(
        page_content=text,
        metadata={
            "document_id": "test-document",
        },
    )

    chunker = RecursiveCharacterChunker(
        chunk_size=100,
        chunk_overlap=20,
    )

    chunks = chunker.split([document])

    for index, chunk in enumerate(chunks):

        print(f"\n--- CHUNK {index} ---")
        print(chunk.page_content)
        print(f"SIZE: {len(chunk.page_content)}")
        print(f"METADATA: {chunk.metadata}")

    assert len(chunks) > 0

    for chunk in chunks:
        assert len(chunk.page_content) <= 100