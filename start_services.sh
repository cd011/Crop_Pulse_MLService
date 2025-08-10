#!/bin/bash

# Start TensorFlow Serving in the background with separate ports for gRPC and HTTP
tensorflow_model_server --model_config_file=/models/model_config.config \
    --port=8501 \
    --rest_api_port=8502 \
    --rest_api_timeout_in_ms=30000 &

# Store the TF Serving PID
TF_SERVING_PID=$!

# Wait for TensorFlow Serving to start
echo "Waiting for TensorFlow Serving to start..."
sleep 5

# Start the FastAPI application
cd /app && python3 api_multi.py &

# Store the FastAPI PID
FASTAPI_PID=$!

# Function to cleanup processes
cleanup() {
    echo "Cleaning up processes..."
    kill $TF_SERVING_PID
    kill $FASTAPI_PID
    exit 0
}

# Setup signal handling
trap cleanup SIGTERM SIGINT SIGQUIT

# Keep the script running
wait