"""
Groq LLM service — handles model invocation with retries, timeout, and output validation.
Follows llm-api-usage-standards: explicit params, retry cap, structured output validation.
"""

import json
from groq import Groq
from app.core.config import settings
from app.core.exceptions import LLMServiceError
from app.core.logging import get_logger

logger = get_logger(__name__)

# Invocation parameters per llm-api-usage-standards
LLM_TEMPERATURE = 0.3
LLM_TIMEOUT_SECONDS = 60
LLM_RETRY_CAP = 2

_client: Groq | None = None


def _get_client() -> Groq:
    """Lazy-initialize the Groq client."""
    global _client
    if _client is None:
        _client = Groq(api_key=settings.GROQ_API_KEY, timeout=LLM_TIMEOUT_SECONDS)
    return _client


def invoke_llm(system_prompt: str, user_prompt: str) -> dict:
    """
    Call Groq with retry logic and JSON output validation.
    Returns parsed dict on success, raises LLMServiceError on failure.
    """
    client = _get_client()
    last_error = None

    for attempt in range(1, LLM_RETRY_CAP + 1):
        try:
            logger.info("LLM call attempt %d/%d | model=%s", attempt, LLM_RETRY_CAP, settings.GROQ_MODEL)

            response = client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=LLM_TEMPERATURE,
                max_tokens=settings.MAX_OUTPUT_TOKENS,
                response_format={"type": "json_object"},
            )

            raw = response.choices[0].message.content
            token_usage = {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            }
            logger.info("LLM response received | tokens=%s", token_usage)

            parsed = json.loads(raw)
            return parsed

        except json.JSONDecodeError as e:
            last_error = e
            logger.warning("LLM returned invalid JSON on attempt %d: %s", attempt, str(e))
        except Exception as e:
            last_error = e
            logger.error("LLM call failed on attempt %d: %s", attempt, str(e))

    logger.error("All LLM retry attempts exhausted. Last error: %s", str(last_error))
    raise LLMServiceError(detail="Resume analysis service is temporarily unavailable. Please try again.")
