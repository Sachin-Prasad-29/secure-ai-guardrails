
async def process_message(message: str) -> dict:
    """
    Temporary chat service.
    We'll integrate an LLM later.
    """

    return {
        "response": f"Your message passed the guardrails: {message}"
    }
