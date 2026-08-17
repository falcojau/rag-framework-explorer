from rag.llm.base_llm import BaseLLM
from rag.prompting.base_prompt import Prompt
from rag.llm.exceptions import LLMGenerationError

from openai import OpenAI, OpenAIError
from openai.types.responses import Response

class OpenAILLM(BaseLLM):
  
  def __init__(
      self, 
      client: OpenAI,     # Dependencia que añadimos para poder usar la API de OpenAI
      model: str,
      temperature: float = 0.0,
  ):
    if client is None:
        raise ValueError("Client can not be None. Please provide an instance of OpenAI client.")
    
    super().__init__(
        model=model,
        temperature=temperature
    )

    self.client = client  # Recibe la dependencia mediante Dependency Injection


  def generate(
      self,
      prompt: Prompt,
  ) -> str:
      """
      Generate a response from the given prompt using OpenAI's API.
      """
      try:
        response = self.client.responses.create(
            model=self.model,                 # Usamos el estado del objeto para establecer el modelo y la temperatura
            input=prompt.text,                # Adaptamos el prompt a la API de OpenAI
            temperature=self.temperature,     # Forma parte del estado del objeto
        )

        return self._parse_response(response)   # Aquí encapsulamos completamente el SDK
      
      except OpenAIError as e:
         raise LLMGenerationError(
            f"Failed to generate response using model"
            f"'{self.model}' for the provided prompt."
         ) from e


  @staticmethod               # Función auxiliar relacionada con la clase, pero independiente de su estado
  def _parse_response(    
        response: Response    # Mejor tipar la respuesta pertenece a la infraestructura de OpenAI
    ) -> str:
        """
        Parse and validate the OpenAI response
        """
        if response.output_text is None:
           raise LLMGenerationError(
              "The model returned an empty response."
           )

        return response.output_text