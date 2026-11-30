from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=1000,
        description="Message envoyé par l'utilisateur"
    ),
    role:str ="user"


class ChatResponse(BaseModel):
    response: str