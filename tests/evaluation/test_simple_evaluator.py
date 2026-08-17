import pytest

from rag.documents.document import Document
from rag.evaluation.simple_evaluator import SimpleEvaluator
from rag.llm.base_llm import BaseLLM
from rag.pipeline.pipeline_result import PipelineResult, PipelineTimings
from rag.prompting.base_prompt import Prompt
from rag.retrieval.retrieved_document import RetrievedDocument


class FakeLLM(BaseLLM):
    """Returns responses from a queue, one per call to generate()."""

    def __init__(self, responses: list[str], model: str = "fake-model"):
        super().__init__(model=model)
        self.responses = list(responses)
        self.prompts = []

    def generate(self, prompt: Prompt) -> str:
        self.prompts.append(prompt)
        return self.responses.pop(0)


def make_pipeline_result(
    answer: str,
    retrieved_documents: list[RetrievedDocument] | None = None,
) -> PipelineResult:
    return PipelineResult(
        retrieved_documents=retrieved_documents or [],
        prompt=Prompt(text="irrelevant"),
        answer=answer,
        timings=PipelineTimings(
            retrieval_ms=0.0,
            prompt_building_ms=0.0,
            generation_ms=0.0,
            total_ms=0.0,
        ),
    )


def make_retrieved_document(content: str) -> RetrievedDocument:
    return RetrievedDocument(document=Document(page_content=content), score=1.0)


def test_simple_evaluator_returns_parsed_scores():
    llm = FakeLLM(responses=["0.8", "0.6"])
    evaluator = SimpleEvaluator(llm)

    result = evaluator.evaluate(
        query="What is the capital of France?",
        result=make_pipeline_result(
            "Paris",
            retrieved_documents=[make_retrieved_document("Paris is the capital of France.")],
        ),
        expected_answer="Paris",
    )

    assert result.answer_score == 0.8
    assert result.retrieval_score == 0.6
    assert len(llm.prompts) == 2
    assert "What is the capital of France?" in llm.prompts[0].text
    assert "Paris" in llm.prompts[0].text
    assert "Paris is the capital of France." in llm.prompts[1].text


def test_simple_evaluator_strips_whitespace_from_score():
    llm = FakeLLM(responses=["  1  \n", "0.5"])
    evaluator = SimpleEvaluator(llm)

    result = evaluator.evaluate(
        query="q",
        result=make_pipeline_result("a"),
        expected_answer="a",
    )

    assert result.answer_score == 1.0
    assert result.retrieval_score == 0.5


def test_simple_evaluator_raises_on_out_of_range_answer_score():
    llm = FakeLLM(responses=["1.5", "0.5"])
    evaluator = SimpleEvaluator(llm)

    with pytest.raises(ValueError):
        evaluator.evaluate(
            query="q",
            result=make_pipeline_result("a"),
            expected_answer="a",
        )


def test_simple_evaluator_raises_on_out_of_range_retrieval_score():
    llm = FakeLLM(responses=["0.5", "-0.1"])
    evaluator = SimpleEvaluator(llm)

    with pytest.raises(ValueError):
        evaluator.evaluate(
            query="q",
            result=make_pipeline_result("a"),
            expected_answer="a",
        )


def test_simple_evaluator_raises_on_non_numeric_score():
    llm = FakeLLM(responses=["not-a-number", "0.5"])
    evaluator = SimpleEvaluator(llm)

    with pytest.raises(ValueError):
        evaluator.evaluate(
            query="q",
            result=make_pipeline_result("a"),
            expected_answer="a",
        )


def test_simple_evaluator_handles_empty_retrieved_documents():
    llm = FakeLLM(responses=["0.7", "0.0"])
    evaluator = SimpleEvaluator(llm)

    result = evaluator.evaluate(
        query="q",
        result=make_pipeline_result("a", retrieved_documents=[]),
        expected_answer="a",
    )

    assert result.retrieval_score == 0.0


def test_simple_evaluator_raises_when_llm_is_none():
    with pytest.raises(ValueError):
        SimpleEvaluator(None)
