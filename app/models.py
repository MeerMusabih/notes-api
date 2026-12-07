"""Pydantic models describing the request and response shapes of the API."""

from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    """Payload accepted when creating a note."""

    title: str = Field(..., min_length=1, max_length=200, description="Short note title")
    content: str = Field(default="", max_length=10_000, description="Note body")


class Note(BaseModel):
    """A stored note as returned by the API."""

    id: str = Field(..., description="Server generated identifier")
    title: str
    content: str


class NoteStats(BaseModel):
    """Aggregate figures about the notes currently stored."""

    count: int = Field(..., ge=0, description="Number of notes")
    total_characters: int = Field(..., ge=0, description="Characters across all titles and contents")
