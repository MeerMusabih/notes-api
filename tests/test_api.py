"""HTTP-level tests covering every endpoint, including edge and error cases."""

from fastapi.testclient import TestClient

MAX_TITLE = 200
MAX_CONTENT = 10_000


def create_note(client: TestClient, title: str = "Note", content: str = "body") -> dict:
    response = client.post("/notes", json={"title": title, "content": content})
    assert response.status_code == 201, response.text
    return response.json()


class TestHealth:
    def test_health_reports_ok(self, client: TestClient) -> None:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


class TestCreateNote:
    def test_create_returns_the_stored_note(self, client: TestClient) -> None:
        note = create_note(client, title="Shopping", content="milk")

        assert note["id"]
        assert note["title"] == "Shopping"
        assert note["content"] == "milk"

    def test_create_without_content_defaults_to_empty_string(self, client: TestClient) -> None:
        response = client.post("/notes", json={"title": "Only a title"})

        assert response.status_code == 201
        assert response.json()["content"] == ""

    def test_create_missing_title_returns_422(self, client: TestClient) -> None:
        response = client.post("/notes", json={"content": "no title"})

        assert response.status_code == 422

    def test_create_empty_title_returns_422(self, client: TestClient) -> None:
        response = client.post("/notes", json={"title": "", "content": "x"})

        assert response.status_code == 422

    def test_create_whitespace_only_title_returns_422(self, client: TestClient) -> None:
        response = client.post("/notes", json={"title": "   ", "content": "x"})

        assert response.status_code == 422

    def test_create_trims_surrounding_whitespace(self, client: TestClient) -> None:
        note = create_note(client, title="  padded  ")

        assert note["title"] == "padded"

    def test_create_title_at_limit_is_accepted(self, client: TestClient) -> None:
        note = create_note(client, title="t" * MAX_TITLE)

        assert len(note["title"]) == MAX_TITLE

    def test_create_title_over_limit_returns_422(self, client: TestClient) -> None:
        response = client.post("/notes", json={"title": "t" * (MAX_TITLE + 1)})

        assert response.status_code == 422

    def test_create_content_at_limit_is_accepted(self, client: TestClient) -> None:
        note = create_note(client, content="c" * MAX_CONTENT)

        assert len(note["content"]) == MAX_CONTENT

    def test_create_content_over_limit_returns_422(self, client: TestClient) -> None:
        response = client.post("/notes", json={"title": "big", "content": "c" * (MAX_CONTENT + 1)})

        assert response.status_code == 422

    def test_create_preserves_special_characters(self, client: TestClient) -> None:
        title = 'Ünïcode ✓ <script>alert("x")</script> & 100%'
        content = "line one\nline two\ttabbed \\ backslash"

        note = create_note(client, title=title, content=content)

        assert note["title"] == title
        assert note["content"] == content

    def test_create_with_malformed_json_returns_422(self, client: TestClient) -> None:
        response = client.post(
            "/notes",
            content=b"{not json",
            headers={"Content-Type": "application/json"},
        )

        assert response.status_code == 422


class TestListNotes:
    def test_list_is_empty_when_store_is_empty(self, client: TestClient) -> None:
        response = client.get("/notes")

        assert response.status_code == 200
        assert response.json() == []

    def test_list_returns_created_notes_in_creation_order(self, client: TestClient) -> None:
        create_note(client, title="First")
        create_note(client, title="Second")

        titles = [note["title"] for note in client.get("/notes").json()]

        assert titles == ["First", "Second"]


class TestGetNote:
    def test_get_returns_the_note(self, client: TestClient) -> None:
        created = create_note(client, title="Find me")

        response = client.get(f"/notes/{created['id']}")

        assert response.status_code == 200
        assert response.json() == created

    def test_get_unknown_id_returns_404(self, client: TestClient) -> None:
        response = client.get("/notes/does-not-exist")

        assert response.status_code == 404
        assert response.json()["detail"] == "Note not found"


class TestDeleteNote:
    def test_delete_removes_the_note(self, client: TestClient) -> None:
        created = create_note(client)

        delete_response = client.delete(f"/notes/{created['id']}")

        assert delete_response.status_code == 204
        assert client.get(f"/notes/{created['id']}").status_code == 404
        assert client.get("/notes").json() == []

    def test_delete_unknown_id_returns_404(self, client: TestClient) -> None:
        response = client.delete("/notes/does-not-exist")

        assert response.status_code == 404

    def test_deleting_twice_returns_404_the_second_time(self, client: TestClient) -> None:
        created = create_note(client)

        assert client.delete(f"/notes/{created['id']}").status_code == 204
        assert client.delete(f"/notes/{created['id']}").status_code == 404


class TestSearchNotes:
    def test_search_matches_title_case_insensitively(self, client: TestClient) -> None:
        create_note(client, title="Groceries", content="milk")
        create_note(client, title="Ideas", content="blog post")

        results = client.get("/notes/search", params={"q": "GROCER"}).json()

        assert [note["title"] for note in results] == ["Groceries"]

    def test_search_matches_content(self, client: TestClient) -> None:
        create_note(client, title="Groceries", content="milk and bread")
        create_note(client, title="Ideas", content="blog post")

        results = client.get("/notes/search", params={"q": "Bread"}).json()

        assert [note["title"] for note in results] == ["Groceries"]

    def test_search_without_matches_returns_empty_list(self, client: TestClient) -> None:
        create_note(client, title="Groceries")

        response = client.get("/notes/search", params={"q": "zzz"})

        assert response.status_code == 200
        assert response.json() == []

    def test_search_without_query_returns_422(self, client: TestClient) -> None:
        assert client.get("/notes/search").status_code == 422

    def test_search_with_empty_query_returns_422(self, client: TestClient) -> None:
        assert client.get("/notes/search", params={"q": ""}).status_code == 422

    def test_search_handles_special_characters(self, client: TestClient) -> None:
        create_note(client, title="100% done", content="a+b = c")
        create_note(client, title="Unrelated", content="nothing here")

        results = client.get("/notes/search", params={"q": "a+b = c"}).json()

        assert [note["title"] for note in results] == ["100% done"]

    def test_search_handles_unicode(self, client: TestClient) -> None:
        create_note(client, title="Café notes", content="naïve")

        results = client.get("/notes/search", params={"q": "CAFÉ"}).json()

        assert [note["title"] for note in results] == ["Café notes"]


class TestStats:
    def test_stats_are_zero_on_empty_store(self, client: TestClient) -> None:
        response = client.get("/notes/stats")

        assert response.status_code == 200
        assert response.json() == {"count": 0, "total_characters": 0}

    def test_stats_count_notes_and_characters(self, client: TestClient) -> None:
        create_note(client, title="abc", content="de")  # 5 characters
        create_note(client, title="f", content="")  # 1 character

        response = client.get("/notes/stats")

        assert response.json() == {"count": 2, "total_characters": 6}
