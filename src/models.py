from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000, description="The message to send to the LLM.")
    temperature: float = Field(0.7, ge=0.0, le=1.0, description="The temperature for the LLM response.")

class ChatResponse(BaseModel):
    answer: str
    model: str
    cached: bool