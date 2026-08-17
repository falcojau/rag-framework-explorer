from abc import ABC, abstractmethod

from rag.prompting.base_prompt import Prompt

class BaseLLM(ABC):
    """
    Existe para desacoplar el framework del proveedor.
    """
    def __init__(
            self, 
            model: str,
            temperature: float = 0.0,
    ):
        if not model:
            raise ValueError("Model can not be empty.")

        self.model = model
        self.temperature = temperature

    @abstractmethod
    def generate(
        self,
        prompt: Prompt,
    ) -> str:
        """
        Genera una respuesta a partir de un prompt dado.
        """
        ...