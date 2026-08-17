from rag.evaluation.base_evaluator import BaseEvaluator
from rag.evaluation.evaluation_result import EvaluationResult
from rag.pipeline.pipeline_result import PipelineResult
from rag.llm.base_llm import BaseLLM
from rag.prompting.base_prompt import Prompt


class SimpleEvaluator(BaseEvaluator):

    def __init__(self, llm: BaseLLM):
        if llm is None:
            raise ValueError("LLM cannot be None.")

        self.llm = llm        

    def evaluate(
        self,
        query: str,
        result: PipelineResult,
        expected_answer: str,
    ) -> EvaluationResult:
        prompt = f"""
        
    You are an evaluator for a Retrieval-Augmented Generation system.

    Evaluate whether the generated answer correctly answers the question

    compared with the expected answer.

    Question:

    {query}

    Expected answer:

    {expected_answer}

    Generated answer:

    {result.answer}

    Return only a score between 0 and 1.

    0 = completely incorrect

    0.5 = partially correct

    1 = completely correct

    """

        score_text = self.llm.generate(
            Prompt(text=prompt)
        )

        retrieval_score = self._evaluate_retrieval(
            query=query,
            result=result,
        )

        answer_score = float(score_text.strip())

        if not 0 <= answer_score <= 1:

            raise ValueError(
                "Evaluator returned a score outside the range 0-1."
            )

        return EvaluationResult(
            retrieval_score=retrieval_score,
            answer_score=answer_score,
        )

    def _evaluate_retrieval(
    self,
    query: str,
    result: PipelineResult,
    ) -> float:

        context = "\n\n".join(
            document.document.page_content
            for document in result.retrieved_documents
        )

        prompt = f"""

    You are evaluating the retrieval quality of a RAG system.

    Determine how relevant the retrieved context is for answering the question.

    Question:

    {query}

    Retrieved context:

    {context}

    Return only a score between 0 and 1.

    0 = completely irrelevant

    0.5 = partially relevant

    1 = highly relevant

    """

        score_text = self.llm.generate(
            Prompt(text=prompt)
        )

        score = float(score_text.strip())

        if not 0 <= score <= 1:

            raise ValueError(
                "Evaluator returned a score outside the range 0-1."
            )

        return score