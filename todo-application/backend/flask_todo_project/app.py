# flask.py
from flask import Flask, request, jsonify
import json
import os
import threading

app = Flask(__name__)

# Define filename for storing todos
FILENAME = "todos.json"
lock = threading.Lock() # To handle concurrent access to the file

def read_todos():
    """Read todos from the JSON file"""
    if not os.path.isfile(FILENAME):
        # Create the file if it doesn't exist
        with open(FILENAME, "w") as file:
            json.dump([], file)
        return []
    else:
        with open(FILENAME, "r") as file:
            return json.load(file)

def get_next_id():
    """Get the next ID for a new todo"""
    todos = read_todos()
    if todos:
        id = max(t["id"] for t in todos) + 1
    else:
        id = 1
    return id

@app.route('/')
def index():
    """Render the index page"""
    return jsonify({"message": "Welcome to the Todo API!"}), 200

@app.route('/api/todos', methods=['GET'])
def get_todos():
    """Endpoint to get all todos"""
    with lock:
        todos = read_todos()
        return jsonify(todos)

@app.route('/api/todos', methods=['POST'])
def create_todo():
    """Endpoint to create a new todo"""
    try:
        with lock:
            data = request.get_json()
            todos = read_todos()
            
            if any(t["text"] == data["text"] for t in todos):
                return jsonify({"detail": "Todo already exists"}), 400
            
            new_todo = {
                "id": get_next_id(),
                "text": data["text"]
            }
            
            todos.append(new_todo)
            with open(FILENAME, "w") as file:
                json.dump(todos, file, indent=2)
                
            return jsonify(new_todo), 201
    except TypeError:
        return jsonify({"detail": "Invalid JSON"}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)