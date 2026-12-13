
from fastapi import FastAPI, HTTPException

from app.guardrails.schemas import ChatRequest
from app.guardrails.input_guard import validate_input
from app.services.chat_service import process_message


app = FastAPI(title="SecureAI Guardrails")


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/chat")
async def chat(request: ChatRequest):

    # Step 1: Validate input
    guardrail_result = validate_input(request.message)

    # Step 2: Reject unsafe requests
    if not guardrail_result.allowed:
        raise HTTPException(
            status_code=403,
            detail={
                "category": guardrail_result.category,
                "reason": guardrail_result.reason
            }
        )

    # Step 3: Process the message
    response = await process_message(request.message)

    return {
        "status": "success",
        "data": response
    }
