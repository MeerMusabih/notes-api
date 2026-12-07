"""Unit tests for the storage layer, independent of HTTP."""

from app.models import NoteCreate
from app.store import NoteStore


def make_store() -> NoteStore:
    return NoteStore()


class TestCreate:
    def test_create_returns_the_payload(self) -> None:
        store = make_store()

        note = store.create(NoteCreate(title="Title", content="Body"))

        assert note.title == "Title"
        assert note.content == "Body"

    def test_create_generates_unique_ids(self) -> None:
        store = make_store()

        ids = {store.create(NoteCreate(title=f"note {i}")).id for i in range(50)}

        assert len(ids) == 50


class TestGet:
    def test_get_returns_none_when_missing(self) -> None:
        assert make_store().get("nope") is None

    def test_get_returns_stored_note(self) -> None:
        store = make_store()
        created = store.create(NoteCreate(title="Kept"))

        assert store.get(created.id) == created


class TestList:
    def test_list_is_empty_initially(self) -> None:
        assert make_store().list() == []

    def test_list_returns_a_snapshot(self) -> None:
        store = make_store()
        store.create(NoteCreate(title="Only"))

        snapshot = store.list()
        snapshot.clear()

        assert len(store.list()) == 1


class TestDelete:
    def test_delete_reports_whether_it_removed_something(self) -> None:
        store = make_store()
        created = store.create(NoteCreate(title="Gone soon"))

        assert store.delete(created.id) is True
        assert store.delete(created.id) is False


class TestSearch:
    def test_search_matches_title_and_content(self) -> None:
        store = make_store()
        store.create(NoteCreate(title="Alpha", content="nothing"))
        store.create(NoteCreate(title="Beta", content="ALPHA inside"))

        results = store.search("alpha")

        assert {note.title for note in results} == {"Alpha", "Beta"}

    def test_search_returns_empty_list_when_nothing_matches(self) -> None:
        store = make_store()
        store.create(NoteCreate(title="Alpha"))

        assert store.search("omega") == []


class TestStats:
    def test_stats_sum_titles_and_contents(self) -> None:
        store = make_store()
        store.create(NoteCreate(title="abc", content="de"))
        store.create(NoteCreate(title="f", content="ghij"))

        assert store.stats() == (2, 10)

    def test_stats_on_empty_store(self) -> None:
        assert make_store().stats() == (0, 0)


class TestClear:
    def test_clear_removes_every_note(self) -> None:
        store = make_store()
        store.create(NoteCreate(title="one"))
        store.create(NoteCreate(title="two"))

        store.clear()

        assert store.list() == []
