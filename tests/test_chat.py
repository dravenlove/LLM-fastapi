from fastapi.testclient import TestClient

from app.api.v1.routes.chat import get_llm_service
from app.main import app
from app.schemas.chat import ChatMessage, ChatRequest, ChatResponse


class FakeLLMService:
    async def chat(self, request: ChatRequest) -> ChatResponse:
        user_message = next(
            message.content for message in request.messages if message.role == "user"
        )
        return ChatResponse(
            model=request.model or "test-model",
            message=ChatMessage(role="assistant", content=f"echo: {user_message}"),
            usage={"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
        )


def test_chat_uses_llm_service_dependency() -> None:
    app.dependency_overrides[get_llm_service] = lambda: FakeLLMService()
    client = TestClient(app)

    response = client.post(
        "/api/v1/chat",
        json={
            "model": "test-model",
            "messages": [{"role": "user", "content": "hello"}],
        },
    )

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["message"]["content"] == "echo: hello"
