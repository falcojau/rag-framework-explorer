from dataclasses import dataclass
from typing import Iterable

from rag.prompting.base_prompt import Prompt
from rag.prompting.prompt_builder import BasePromptBuilder
from rag.documents.document import Document


@dataclass
class SimplePromptBuilder(BasePromptBuilder):

  def build(
      self,
      query: str,
      documents: Iterable[Document]
  ) -> Prompt:
      """
      Construye un prompt simple a partir de una consulta y los documentos recuperados.
      """
      context = "\n\n".join(
         document.page_content for document in documents
      )

      prompt = f"""
You are a helpful assistant.

Answer using only the provided context.

If the answer is not in the context, say you don't know.

Context:

{context}

Question:

{query}

Answer:
"""
      return Prompt(text=prompt)