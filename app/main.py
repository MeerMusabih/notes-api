"""FastAPI application exposing the notes API."""

from fastapi import FastAPI, HTTPException, Query, status

from .models import Note, NoteCreate, NoteStats
from .store import NoteStore

app = FastAPI(title="Notes API", version="0.1.0")
store = NoteStore()


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness probe used by Docker, CI and the hosting platform."""
    return {"status": "ok"}


@app.post("/notes", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate) -> Note:
    """Create a note and return it with its generated id."""
    return store.create(payload)


@app.get("/notes", response_model=list[Note])
def list_notes() -> list[Note]:
    """Return every stored note."""
    return store.list()


@app.get("/notes/search", response_model=list[Note])
def search_notes(
    q: str = Query(..., min_length=1, max_length=200, description="Text to look for"),
) -> list[Note]:
    """Search notes by title or content (case-insensitive).

    Declared before ``/notes/{note_id}`` so that the literal path segment is
    matched first instead of being treated as a note id.
    """
    return store.search(q)


@app.get("/notes/stats", response_model=NoteStats)
def note_stats() -> NoteStats:
    """Return aggregate counts for the notes currently stored."""
    count, total_characters = store.stats()
    return NoteStats(count=count, total_characters=total_characters)


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: str) -> Note:
    """Return a single note or 404 if it does not exist."""
    note = store.get(note_id)
    if note is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
    return note


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: str) -> None:
    """Delete a note or 404 if it does not exist."""
    if not store.delete(note_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
