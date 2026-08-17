from abc import ABC, abstractmethod

from rag.pipeline.pipeline_result import PipelineResult
from rag.evaluation.evaluation_result import EvaluationResult


class BaseEvaluator(ABC):

    @abstractmethod
    def evaluate(
        self,
        query: str,
        result: PipelineResult,
        expected_answer: str,
    ) -> EvaluationResult:
        ...