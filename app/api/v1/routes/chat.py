from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm import LLMService, get_llm_service

router = APIRouter()


@router.post("", response_model=ChatResponse)
async def create_chat_completion(
    request: ChatRequest,
    llm_service: Annotated[LLMService, Depends(get_llm_service)],
) -> ChatResponse:
    try:
        return await llm_service.chat(request)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc
