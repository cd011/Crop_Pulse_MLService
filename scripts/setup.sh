#!/bin/bash

# Plant Disease Detection Docker Service Setup Script

echo "Setting up Plant Disease Detection Docker Service..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "ERROR: Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "SUCCESS: Docker and Docker Compose are installed"

# Create models directory if it doesn't exist
if [ ! -d "models" ]; then
    echo "Creating models directory..."
    mkdir -p models
    echo "WARNING: Please add your TensorFlow SavedModel files to the models/ directory"
    echo "   Expected structure:"
    echo "   models/"
    echo "   ├── apple_model/"
    echo "   │   └── 1/"
    echo "   │       ├── saved_model.pb"
    echo "   │       └── variables/"
    echo "   └── ... (other plant models)"
fi

# Build the Docker image
echo "Building Docker image..."
docker build -t plant-disease-service .

if [ $? -eq 0 ]; then
    echo "SUCCESS: Docker image built successfully"
else
    echo "ERROR: Failed to build Docker image"
    exit 1
fi

echo ""
echo "SUCCESS: Setup completed successfully!"
echo ""
echo "To start the service, run:"
echo "  docker-compose up"
echo ""
echo "Or manually:"
echo "  docker run -p 8501:8501 -p 8502:8502 -p 8000:8000 --name plant_disease_service_container plant-disease-service"
echo ""
echo "The API will be available at:"
echo "  - FastAPI: http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - TF Serving HTTP: http://localhost:8502"
echo "  - TF Serving gRPC: localhost:8501"
