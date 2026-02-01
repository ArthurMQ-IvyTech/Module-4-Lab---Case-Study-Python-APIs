from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(200))
    author = db.Column(db.String(200))
    publisher = db.Column(db.String(200))

    def __repr__(self):
        return f"Book: {self.book_name}, Author: {self.author}, Publisher: {self.publisher}"

@app.route('/')
def index():
    return 'Hello!'

@app.route('/Books')
def get_books():
    books = Book.query.all()
    output = []
    for book in books:
        book_data = {'Book Title':book.book_name, 'Author':book.author, 'Publisher':book.publisher}
        output.append(book_data)
    return {"books": output}

# CRUD methods
# Create - 'POST'
# Read - 'GET'
# Update - 'PUT'
# Delete - 'DELETE'

@app.route('/Books', methods=['POST'])
def add_book():
    book = Book(book_name=request.json['Book Title'], author=request.json['Author'], publisher=request.json['Publisher'])
    db.session.add(book)
    db.session.commit()
    return {'id': book.id}

@app.route('/Books/<id>', methods=['GET'])
def get_book(id):
    book = Book.query.get_or_404(id)
    return {'Book Title':book.book_name, 'Author':book.author, 'Publisher':book.publisher}

@app.route('/Books/<id>', methods = ['PUT'])
def update_book():
    book = Book.query.get(id)
    if book is None:
        return {'Error': 'Book not found'}
    data = request.get_json()
    if 'Book Title' in data:
        book.book_name = data['Book Title']
    if 'Author' in data:
        book.author = data['Author']
    if 'Publisher' in data:
        book.publisher = data['Publisher']
    db.session.commit()
    return {'id': book.id, 'Message': 'Update complete'}

@app.route('/Books/<id>', methods=['DELETE'])
def delete_book():
    book = Book.query.get(id)
    if book is None:
        return {'Error': 'Book not found'}
    db.session.delete(book)
    db.session.commit()
    return {'Message': 'Delete method complete'}


if __name__ == '__main__':
    with app.app_context():
        db.create_tables()
    app.run(debug=True)

