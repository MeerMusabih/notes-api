"""In-memory note storage.

The store is deliberately simple: a dictionary guarded by a lock so that it is
safe when the ASGI server handles several requests concurrently. Data lives
only in process memory, which is fine for a demo service and keeps the
container tiny.
"""

from __future__ import annotations

import threading
import uuid
from typing import Optional

from .models import Note, NoteCreate


class NoteStore:
    """Thread-safe, process-local collection of notes."""

    def __init__(self) -> None:
        self._notes: dict[str, Note] = {}
        self._lock = threading.Lock()

    def create(self, payload: NoteCreate) -> Note:
        note = Note(id=uuid.uuid4().hex, title=payload.title, content=payload.content)
        with self._lock:
            self._notes[note.id] = note
        return note

    def list(self) -> list[Note]:
        with self._lock:
            return list(self._notes.values())

    def search(self, query: str) -> list[Note]:
        """Return notes whose title or content contains ``query``.

        Matching is case-insensitive and deliberately simple: it is a
        substring check rather than a tokenised full-text search, which is
        enough for a demo service.
        """
        needle = query.casefold()
        with self._lock:
            return [
                note
                for note in self._notes.values()
                if needle in note.title.casefold() or needle in note.content.casefold()
            ]

    def stats(self) -> tuple[int, int]:
        """Return ``(note_count, total_characters)`` for the current store."""
        with self._lock:
            notes = list(self._notes.values())
        total = sum(len(note.title) + len(note.content) for note in notes)
        return len(notes), total

    def get(self, note_id: str) -> Optional[Note]:
        with self._lock:
            return self._notes.get(note_id)

    def delete(self, note_id: str) -> bool:
        with self._lock:
            return self._notes.pop(note_id, None) is not None

    def clear(self) -> None:
        """Remove every note. Used by tests to isolate cases."""
        with self._lock:
            self._notes.clear()
