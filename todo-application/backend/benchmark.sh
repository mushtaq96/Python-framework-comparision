#!/bin/bash

# Config
REQUESTS=1000 # Number of requests to send
CONCURRENCY=100  # Concurrency level, simultaneous requests
TEST_DATA='{"text": "Test todo"}'  # Payload for POST requests

# Clear files
rm -f ./fastapi_todo_project/todos.json ./django_todo_project/todos.json ./flask_todo_project/todos.json

benchmark() {
    local name=$1 url=$2 endpoint=$3
    
    echo -e "\n\033[1mBenchmarking ${name} (${REQUESTS} req, ${CONCURRENCY} concurrent)...\033[0m"
    
    # Warm-up, prepare the server resources 
    curl -s -o /dev/null -X POST "${url}${endpoint}" \
        -H "Content-Type: application/json" -d "$TEST_DATA"
    
    # Main test, xargs to distribute requests across multiple processes
    start=$(date +%s.%N)
    seq $REQUESTS | xargs -I{} -P $CONCURRENCY \
        curl -s -o /dev/null -X POST "${url}${endpoint}" \
        -H "Content-Type: application/json" -d "{\"text\": \"Test todo {}\"}"
    elapsed=$(echo "$(date +%s.%N) - $start" | bc)
    
    # Results
    echo "---------------------------------"
    echo "Framework: $name"
    echo "Total time: $elapsed seconds"
    echo "Throughput: $(echo "scale=2; $REQUESTS/$elapsed" | bc) req/s"
    echo "Concurrency: $CONCURRENCY"
    echo "---------------------------------"
}

benchmark "FastAPI" "http://localhost:8000" "/api/todos"
benchmark "Django" "http://127.0.0.1:8001" "/api/todos/create"
benchmark "Flask" "http://127.0.0.1:5000" "/api/todos"

echo -e "\nBenchmark complete!"