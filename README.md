# Todo Application Framework Comparison

This repository contains a performance comparison between three popular Python web frameworks (FastAPI, Flask, and Django) implementing a todo application. The project includes benchmarking tools and visualizations to compare their performance characteristics.

## Project Structure
```markdown
python-todo-framework-benchmark/
├── README.md
└── todo-application/
    └── backend/
        ├── benchmark.sh
        ├── django_todo_project/
        ├── fastapi_todo_project/
        └── flask_todo_project/
```

## Getting Started

1. Clone the repository:
```bash
git clone https://github.com/syedmehdimushtaq.bok/python-todo-framework-benchmark.git
```

2. Install dependencies:
```bash
cd todo-application/backend
pip install -r requirements.txt
```
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate

## Running the Applications

1. FastAPI (port 8000):
```bash
cd fastapi_todo_project
uvicorn app:app --reload
```

2. Flask (port 5000):
```bash
cd flask_todo_project
flask --app app run
```

3. Django (port 8001):
```bash
cd django_todo_project
python manage.py runserver 8001
```

## Running Benchmarks

1. Execute the benchmark script:
```bash
./benchmark.sh > output.txt
```

2. Generate visualizations:
```bash
python visualize.py < output.txt
```

## API Endpoints

### FastAPI
- GET http://localhost:8000/api/todos
- POST http://localhost:8000/api/todos
  ```json
  {
    "text": "Buy shoes"
  }
  ```

### Flask
- GET http://localhost:5000/api/todos
- POST http://localhost:5000/api/todos
  ```json
  {
    "text": "Buy shoes"
  }
  ```

### Django
- GET http://localhost:8001/api/todos/
- POST http://localhost:8001/api/todos/create
  ```json
  {
    "text": "Buy shoes"
  }
  ```

![alt text](Folder Structure.png)