from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    # strip spaces at both ends; reject any field we didn't define
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    text: str = Field(min_length=1, max_length=4000)  # validations for incoming requests


class ChatResponse(BaseModel):
    reply: str