from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
import json
import os
from django.views.decorators.csrf import csrf_exempt
import threading

# Define filename for storing todos
FILENAME = "todos.json"
lock = threading.Lock()  # To handle concurrent access to the file

def read_todos():
    try:
        # Try to read existing file
        with open(FILENAME, 'r') as f:
            todos = json.load(f)
            if not isinstance(todos, list):  # Verify it's a list
                raise ValueError("Invalid data format")
            return todos
    except (FileNotFoundError, json.JSONDecodeError, ValueError):
        # If any error occurs, initialize a clean file
        with open(FILENAME, 'w') as f:
            json.dump([], f)
        return []  # Always return a list

def get_next_id():
    """Get the next ID for a new todo"""
    todos = read_todos()
    if todos:
        id = max(t["id"] for t in todos) + 1
    else:
        id = 1
    return id

@csrf_exempt 
@require_http_methods(["GET"])
def get_todos(request):
    with lock:
        """Endpoint to get all todos"""
        todos = read_todos()
        return JsonResponse(todos, safe=False)

@csrf_exempt 
@require_http_methods(["POST"])
def create_todo(request):
    """Endpoint to create a new todo"""
    try:
        with lock:            
            data = json.loads(request.body)
            todos = read_todos()
            
            if any(t["text"] == data["text"] for t in todos):
                return JsonResponse(
                    {"detail": "Todo already exists"},
                    status=400
                )
                
            new_todo = {
                "id": get_next_id(),
                "text": data["text"]
            }
            
            todos.append(new_todo)
            with open(FILENAME, "w") as file:
                json.dump(todos, file, indent=2)
                
            return JsonResponse(new_todo, status=201)
    except json.JSONDecodeError:
        return JsonResponse(
            {"detail": "Invalid JSON"},
            status=400
        )