# Scripts Directory

This directory contains utility scripts for the Plant Disease Detection Docker Service.

## Available Scripts

### setup.sh
A bash script to set up the Docker environment and build the image.

**Usage:**
```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

**What it does:**
- Checks if Docker and Docker Compose are installed
- Creates the models directory if it doesn't exist
- Builds the Docker image
- Provides instructions for running the service

### test_api.py
A Python script to test the API functionality.

**Usage:**
```bash
python scripts/test_api.py
```

**What it does:**
- Tests if the API is running and accessible
- Tests prediction endpoints with sample images
- Provides detailed test results

**Note:** You'll need to provide sample images in a `test_images/` directory for the tests to work properly.

### start_ngrok.sh
A bash script to easily start ngrok tunnel for exposing the service over the internet.

**Usage:**
```bash
chmod +x scripts/start_ngrok.sh
./scripts/start_ngrok.sh
```

**What it does:**
- Checks if ngrok is installed
- Verifies if the Docker service is running
- Starts ngrok tunnel on port 8000
- Provides the public URL for external access

**Prerequisites:**
- ngrok installed and authenticated
- Docker service running on port 8000

## Creating Test Images

To use the test script, create a `test_images/` directory in the project root and add sample images:

```
test_images/
├── tomato_sample.jpg
├── apple_sample.jpg
└── corn_sample.jpg
```

## Running Scripts

Make sure you're in the project root directory when running these scripts:

```bash
# Make setup script executable (Linux/Mac)
chmod +x scripts/setup.sh

# Run setup
./scripts/setup.sh

# Run tests (after starting the service)
python scripts/test_api.py
```
