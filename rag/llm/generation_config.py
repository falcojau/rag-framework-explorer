from dataclasses import dataclass

@dataclass
class GenerationConfig:
    max_tokens: int | None = None