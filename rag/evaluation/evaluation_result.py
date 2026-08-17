from dataclasses import dataclass


@dataclass
class EvaluationResult:
    retrieval_score: float
    answer_score: float