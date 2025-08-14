import sqlite3

class DatabaseHandler:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        """Initializes the tables in the Database."""
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL UNIQUE
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS cards (
                id INTEGER PRIMARY KEY,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                box_number INTEGER NOT NULL,
                last_reviewed DATETIME,
                category_id INTEGER,
                FOREIGN KEY (category_id) REFERENCES categories (id)
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS boxes (
                id INTEGER PRIMARY KEY, 
                category_id INTEGER NOT NULL,
                box_number INTEGER NOT NULL,
                review_interval INTEGER NOT NULL,
                FOREIGN KEY (category_id) REFERENCES categories (id),
                UNIQUE(category_id, box_number)
            )
        ''')
        self.conn.commit()

    def add_category(self, category_name):
        """Adds a new category to the Database and returns its ID or returns the ID of an existing one."""
        self.cursor.execute("SELECT id FROM categories WHERE name = ?", (category_name,))
        result = self.cursor.fetchone()

        if result:
            return result[0]
        else:
            self.cursor.execute("INSERT INTO categories (name) VALUES (?)", (category_name,))
            self.conn.commit()
            return self.cursor.lastrowid

    def add_card(self, card_question, card_answer, category_id, box_number, last_reviewed=None):
        """Ads a new card to the Database and returns its ID."""
        self.cursor.execute('''
            INSERT INTO cards (question, answer, box_number, last_reviewed, category_id)
            VALUES (?, ?, ?, ?, ?)
            ''',
            (card_question, card_answer, box_number, last_reviewed, category_id)
        )
        self.conn.commit()
        return self.cursor.lastrowid

    def close_connection(self):
        self.conn.close()