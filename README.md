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

2. Create virtual environment
```bash
python -m venv .venv
# Activate virtual environment
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
```

3. Install dependencies:
```bash
cd todo-application/backend
pip install -r requirements.txt
```



## Running the Applications

![alt text](Folder Structure.png)

Before running the benchmark script, ensure all three servers are running:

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

![alt text](Benchmark Architecture.png)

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

## Performance Results

![alt text](todo-application/backend/total_time_bar.png)

## Why FastAPI for Dopla?

FastAPI's features make it particularly suitable for Dopla's German AI processing system:

1. **High-Performance Processing**
 - Efficient handling of concurrent document processing
 - Fast response times for real-time bid analysis
 - Scalable architecture for large document volumes

2. **Modern Integration**
 - Easy integration with Large language models
 - Efficient API endpoints for bid data
 - Strong typing for reliable data processing

3. **Development Efficiency**
 - Rapid prototyping for new features
 - Automatic documentation for API endpoints
 - Modern async support for concurrent operations