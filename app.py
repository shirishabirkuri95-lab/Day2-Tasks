from flask import Flask, request, jsonify
from library import Library

app = Flask(__name__)
lib = Library()

@app.route('/')
def home():
    return jsonify({"message": "Library API is running"})

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(lib.list_books())

@app.route('/books', methods=['POST'])
def add_book():
    data = request.json
    result = lib.add_book(data['title'], data['author'])
    return jsonify({"message": result})

@app.route('/books/<title>', methods=['GET'])
def search_book(title):
    result = lib.search_book(title)
    return jsonify({"result": result})

@app.route('/books/<title>/issue', methods=['POST'])
def issue_book(title):
    result = lib.issue_book(title)
    return jsonify({"message": result})

@app.route('/books/<title>/return', methods=['POST'])
def return_book(title):
    result = lib.return_book(title)
    return jsonify({"message": result})

if __name__ == '__main__':
    app.run(debug=True)
