from core.card import Card

def test_card_initialization():
    """Test that a new card is initialized correctly."""

    question = "Is this working?"
    category = "testing"
    box = 2

    card = Card(question, category, box)

    assert card.question == question
    assert card.category == category
    assert box == box