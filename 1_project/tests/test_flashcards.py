from smart_academic_assistant.flashcards import FlashcardStore


def test_flashcard_add_and_due(tmp_path):
    storage = tmp_path / "fc.json"
    fs = FlashcardStore(storage=storage)
    card = fs.add_card("Q1", "A1")
    due = fs.list_due()
    assert any(c.id == card.id for c in due)


def test_flashcard_review_update(tmp_path):
    storage = tmp_path / "fc2.json"
    fs = FlashcardStore(storage=storage)
    card = fs.add_card("Q2", "A2")
    updated = fs.update_after_review(card.id, quality=5)
    assert updated is not None
    assert updated.repetitions >= 1
