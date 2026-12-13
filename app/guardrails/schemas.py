from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    user_id: int
    message: str = Field(
        min_length=1,
        max_length=5000
    )


class GuardrailResult(BaseModel):
    allowed: bool
    category: str
    reason: str | None = None