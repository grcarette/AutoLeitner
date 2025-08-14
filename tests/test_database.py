import pytest
import os
from data.database import DatabaseHandler

@pytest.fixture
def db_handler():
    db_path = "test_leitner.db"
    if os.path.exists(db_path):
        os.remove(db_path)

    handler = DatabaseHandler(db_path)
    yield handler

    handler.close_connection()
    os.remove(db_path)

def test_Database_initialization(db_handler):
    assert os.path.exists("test_leitner.db")

    cursor = db_handler.conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [table[0] for table in cursor.fetchall()]

    assert "cards" in tables
    assert "categories" in tables
    assert "boxes" in tables

def test_add_category(db_handler):
    category_name = "Math"

    db_handler.add_category(category_name)

    cursor = db_handler.conn.cursor()
    cursor.execute("SELECT name FROM categories WHERE name = ?", (category_name,))

    result = cursor.fetchone()

    assert result is not None
    assert result[0] == category_name

def test_add_card(db_handler):
    category_name = "Math"
    card_question = "What is 2 + 3"
    card_answer = "5"
    box_number = 1
    last_reviewed = None

    category_id = db_handler.add_category(category_name)

    db_handler.add_card(card_question, card_answer, category_id, box_number=1)

    cursor = db_handler.conn.cursor()
    cursor.execute("SELECT question, answer, box_number, last_reviewed, category_id FROM cards WHERE question = ?", (card_question,))
    result = cursor.fetchone()

    assert result is not None
    assert result[0] == card_question
    assert result[1] == card_answer
    assert result[2] == box_number
    assert result[3] == last_reviewed
    assert result[4] == category_id

def test_add_category_duplicate(db_handler):
    category_name = "Math"

    first_id = db_handler.add_category(category_name)
    second_id = db_handler.add_category(category_name)

    assert first_id == second_id

    cursor = db_handler.conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM categories WHERE name = ?", (category_name,))
    count = cursor.fetchone()[0]
    assert count == 1
    

