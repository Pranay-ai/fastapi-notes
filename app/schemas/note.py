# app/schemas/note.py
from pydantic import BaseModel, Field

class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)

class NoteRead(BaseModel):
    id: int
    title: str
    body: str

    model_config = {"from_attributes": True}
