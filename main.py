from data.database import DatabaseHandler

if __name__ == "__main__":
    db_handler = DatabaseHandler("leitner_cards.db")

    category_id = db_handler.add_category("Math")

    db_handler.add_card(
        "What is 2 + 3?",
        "5",
        category_id,
        box_number=1
    )

    print("Card added successfully!")

    #create a card
    #retrieve a card