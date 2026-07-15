from openai import AsyncOpenAI, OpenAIError

from app.core.config import Settings, settings
from app.schemas.chat import ChatMessage, ChatRequest, ChatResponse


class LLMService:
    def __init__(self, app_settings: Settings) -> None:
        self._settings = app_settings

    def _client(self) -> AsyncOpenAI:
        if not self._settings.llm_api_key:
            raise RuntimeError("LLM_API_KEY is not configured.")

        kwargs: dict[str, str | float] = {
            "api_key": self._settings.llm_api_key,
            "timeout": self._settings.llm_timeout_seconds,
        }
        if self._settings.llm_base_url:
            kwargs["base_url"] = self._settings.llm_base_url

        return AsyncOpenAI(**kwargs)

    async def chat(self, request: ChatRequest) -> ChatResponse:
        model = request.model or self._settings.llm_model
        if not model:
            raise ValueError("A chat model must be configured or provided.")

        try:
            completion = await self._client().chat.completions.create(
                model=model,
                messages=[message.model_dump() for message in request.messages],
                temperature=request.temperature,
                max_tokens=request.max_tokens,
            )
        except OpenAIError as exc:
            raise RuntimeError(f"LLM provider request failed: {exc}") from exc

        choice = completion.choices[0]
        content = choice.message.content or ""
        usage = completion.usage.model_dump() if completion.usage else None

        return ChatResponse(
            model=completion.model,
            message=ChatMessage(role="assistant", content=content),
            usage=usage,
        )


def get_llm_service() -> LLMService:
    return LLMService(settings)
