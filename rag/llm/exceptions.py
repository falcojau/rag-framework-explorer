class LLMError(Exception):
    """
    Base exception for all LLM-related errors.
    """

class LLMGenerationError(LLMError):
    """
    Raised when an LLM fails to generate a response.
    """