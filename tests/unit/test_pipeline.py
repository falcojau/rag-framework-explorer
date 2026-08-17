from rag.pipeline.rag_pipeline import RAGPipeline
from rag.prompting.base_prompt import Prompt
from rag.documents.document import Document
from rag.retrieval.retrieved_document import RetrievedDocument


class FakeRetriever:

    def retrieve_with_scores(
        self,
        query,
        k=5,
        document_id=None,
    ):
        return [
            RetrievedDocument(
                document=Document(
                    id="doc-1",
                    page_content="Contenido relevante",
                ),
                score=0.95,
            )
        ]


class FakePromptBuilder:

    def build(self, query, documents):
        return Prompt(
            text=f"Prompt generado para: {query}"
        )


class FakeLLM:

    def generate(self, prompt):
        return "Respuesta generada"


def test_rag_pipeline_executes_complete_flow():

    pipeline = RAGPipeline(
        llm=FakeLLM(),
        retriever=FakeRetriever(),
        prompt_builder=FakePromptBuilder(),
    )

    result = pipeline.execute(
        query="¿Cuál es la pregunta?",
        document_id="document-123",
    )

    assert result.answer == "Respuesta generada"

    assert result.prompt.text == (
        "Prompt generado para: ¿Cuál es la pregunta?"
    )

    assert len(result.retrieved_documents) == 1

    assert (
        result.retrieved_documents[0].document.page_content
        == "Contenido relevante"
    )

    assert result.retrieved_documents[0].score == 0.95