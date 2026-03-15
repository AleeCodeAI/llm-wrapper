from openai import OpenAI, APIConnectionError, APIStatusError, APITimeoutError
from credentials import get_llm_settings
from pydantic import BaseModel
from decorator.decorators import llm_cache, llm_logger, llm_retry

settings = get_llm_settings()

class APIError(Exception):
    """
    Custom exception for LLM API errors.
    Wraps the original exception and optionally stores HTTP status code.
    """
    def __init__(self, message: str, status_code: int | None = None, original: Exception | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.original = original

    def __str__(self):
        base = super().__str__()
        return f"[HTTP {self.status_code}] {base}" if self.status_code else base


class LLMResponse(BaseModel):
    """
    Pydantic model representing the response from an LLM call.
    Includes content, model info, token usage, finish reason, response ID, and optional cost.
    """
    content: str
    model: str
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    finish_reason: str
    response_id: str
    total_cost: float | None = None

    def __str__(self) -> str:
        cost_str = f"${self.total_cost:.6f}" if self.total_cost is not None else "N/A"
        return (
            f"Answer      : {self.content}\n"
            f"---\n"
            f"Response ID : {self.response_id}\n"
            f"Model       : {self.model}\n"
            f"Tokens      : {self.prompt_tokens} prompt + {self.completion_tokens} completion = {self.total_tokens} total\n"
            f"Cost        : {cost_str}\n"
            f"Finish      : {self.finish_reason}"
        )


class LLMCall:
    """
    A lightweight wrapper for making LLM API calls via OpenRouter.

    Features:
    - Structured response using LLMResponse
    - Automatic error handling via APIError
    - Retry, logging, and caching via decorators
    - Named class methods for common models
    - Static method to rewrite prompts for clarity
    """

    default_model = "gpt-4.1-mini"
    rewrite_model = "meta-llama/llama-3.1-70b-instruct"

    def __init__(self, user_prompt: str, system_prompt: str, model: str | None = None):

        self.api_key = settings.OPENROUTER_API_KEY.get_secret_value()
        self.api_url = settings.OPENROUTER_URL
        self.model = model or self.default_model
        self.temperature = settings.TEMPERATURE
        self.max_tokens = settings.MAX_TOKENS
        self.user_prompt = user_prompt
        self.system_prompt = system_prompt

    @llm_retry(max_retries=3)
    @llm_logger
    @llm_cache
    def generate_response(self) -> LLMResponse:
        """
        Generate a response from the LLM API.

        Decorator order:
          @llm_retry   — outermost: retries the full decorated call on failure
          @llm_logger  — middle: logs every real execution (cache misses only)
          @llm_cache   — innermost: returns cached result before hitting the API
        """
        client = OpenAI(api_key=self.api_key, base_url=self.api_url, max_retries=0)

        try:
            response = client.chat.completions.create(
                model=self.model,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": self.user_prompt},
                ],
            )
        except APITimeoutError as e:
            raise APIError("Request timed out.", original=e) from e
        except APIConnectionError as e:
            raise APIError("Could not connect to the API.", original=e) from e
        except APIStatusError as e:
            raise APIError(e.message, status_code=e.status_code, original=e) from e
        except Exception as e:
            raise APIError(f"Unexpected error: {e}", original=e) from e

        choice = response.choices[0]
        usage = response.usage

        return LLMResponse(
            content=choice.message.content,
            model=response.model,
            prompt_tokens=usage.prompt_tokens,
            completion_tokens=usage.completion_tokens,
            total_tokens=usage.total_tokens,
            finish_reason=choice.finish_reason,
            response_id=response.id,
            total_cost=getattr(usage, "total_cost", None),
        )

    @staticmethod
    def rewrite_prompt(user_prompt: str) -> str:
        """
        Rewrite a user prompt to make it clearer and more concise.
        Uses the model defined in LLM.rewrite_model.
        """
        response = LLMCall(
            user_prompt=user_prompt,
            system_prompt="You are a query rewriter specialist. Rewrite the user prompt to be more clear and concise. Only give the rewritten prompt without any explanation.",
            model=LLMCall.rewrite_model,
        ).generate_response()
        return response.content

    @classmethod
    def gpt_4(cls, user_prompt: str, system_prompt: str) -> "LLMCall":
        return cls(user_prompt, system_prompt, "openai/gpt-4")

    @classmethod
    def claude_3_haiku(cls, user_prompt: str, system_prompt: str) -> "LLMCall":
        return cls(user_prompt, system_prompt, "anthropic/claude-3-haiku")

    @classmethod
    def gemini_2_flash(cls, user_prompt: str, system_prompt: str) -> "LLMCall":
        return cls(user_prompt, system_prompt, "google/gemini-2.0-flash-001")
