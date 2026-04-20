from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DB = 'books.db'

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/api/books', methods=['GET'])
def get_books():
    conn = get_db()
    books = conn.execute('SELECT * FROM books').fetchall()
    conn.close()
    return jsonify([dict(b) for b in books])

@app.route('/api/books', methods=['POST'])
def add_book():
    data = request.get_json()
    conn = get_db()
    conn.execute('INSERT INTO books (title, author) VALUES (?, ?)', (data['title'], data['author']))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Book added'}), 201

@app.route('/api/books/<int:id>', methods=['DELETE'])
def delete_book(id):
    conn = get_db()
    conn.execute('DELETE FROM books WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Book deleted'})

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
