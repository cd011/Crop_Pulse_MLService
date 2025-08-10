#!/bin/bash

# Plant Disease Detection Service - ngrok Tunnel Script

echo "Starting ngrok tunnel for Plant Disease Detection Service..."

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "ERROR: ngrok is not installed. Please install ngrok first from https://ngrok.com"
    exit 1
fi

# Check if Docker service is running
if ! docker ps | grep -q "plant_disease_service_container"; then
    echo "WARNING: Plant Disease Service container is not running."
    echo "Please start the service first:"
    echo "  docker run -p 8501:8501 -p 8502:8502 -p 8000:8000 --name plant_disease_service_container plant-disease-service"
    echo ""
    read -p "Do you want to continue anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "SUCCESS: Starting ngrok tunnel on port 8000..."
echo "The service will be available at the ngrok URL shown below."
echo "Press Ctrl+C to stop the tunnel."
echo ""

# Start ngrok tunnel
ngrok http 8000

echo ""
echo "ngrok tunnel stopped."
