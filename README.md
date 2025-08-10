# Plant Disease Detection Docker Service

A Docker containerized service for plant disease detection using TensorFlow Serving and FastAPI. This service provides a REST API for classifying plant diseases from uploaded images.

## Features

- **Multi-model Support**: Supports any number of plant types with separate models for each plant
- **Scalable Architecture**: Easy to add new plant types by training separate models
- **TensorFlow Serving**: Uses TensorFlow Serving for efficient model inference
- **FastAPI**: Modern, fast web framework for building APIs
- **Docker Containerization**: Easy deployment and scaling
- **CORS Support**: Cross-origin resource sharing enabled for web applications

## Supported Plant Types

This service is designed to support any number of plant types. Each plant type requires:

1. **Separate Training**: Train a dedicated model for each plant type
2. **Model Organization**: Place each plant's model in its own directory
3. **Configuration**: Update the model configuration file to include new plant types

### Example Plant Types (Configurable)

The service can support any plant types you train models for. Common examples include:
- Apple (scab, rust, black rot, healthy)
- Bell Pepper (bacterial spot, healthy)
- Cherry (powdery mildew, healthy)
- Corn (gray leaf spot, common rust, northern leaf blight, healthy)
- Grape (black rot, esca, leaf blight, healthy)
- Peach (bacterial spot, healthy)
- Potato (early blight, late blight, healthy)
- Strawberry (leaf scorch, healthy)
- Tomato (bacterial spot, early blight, late blight, leaf mold, septoria leaf spot, spider mites, target spot, yellow leaf curl virus, mosaic virus, healthy)

**Note**: The specific diseases and number of classes depend on your training data and model architecture.

## Quick Start

### Prerequisites

- Docker installed on your system
- Plant disease models in TensorFlow SavedModel format

### Building and Running

1. **Build the Docker image:**
   ```bash
   docker build -t plant-disease-service .
   ```

2. **Run the container:**
   ```bash
   docker run -p 8501:8501 -p 8502:8502 -p 8000:8000 --name plant_disease_service_container plant-disease-service
   ```

### Alternative Commands

```bash
# Alternative build command
docker build -t plant-disease-classifier .

# Alternative run command
docker run -p 8501:8501 -p 8000:8000 --name plant_disease_service_container plant-disease-classifier
```

## Exposing Service Over Internet with ngrok

If you want to make your locally hosted service accessible over the internet, you can use ngrok to create a secure tunnel.

### Prerequisites

1. **Install ngrok**: Download from [ngrok.com](https://ngrok.com) and sign up for a free account
2. **Get your authtoken**: After signing up, get your authtoken from the ngrok dashboard

### Setup ngrok

1. **Authenticate ngrok**:
   ```bash
   ngrok config add-authtoken YOUR_AUTH_TOKEN
   ```

2. **Start your Docker service** (make sure it's running on port 8000):
   ```bash
   docker run -p 8501:8501 -p 8502:8502 -p 8000:8000 --name plant_disease_service_container plant-disease-service
   ```

3. **Create ngrok tunnel**:
   ```bash
   ngrok http 8000
   ```

### Using the Exposed Service

After running ngrok, you'll get a public URL like:
```
https://abc123.ngrok.io
```

You can now access your service from anywhere using this URL:

```bash
# Test the API endpoint
curl -X POST "https://abc123.ngrok.io/predict" \
     -H "Content-Type: multipart/form-data" \
     -F "plant_type=tomato" \
     -F "file=@path/to/your/image.jpg"
```

### ngrok Dashboard

- **Local URL**: http://localhost:4040 (ngrok web interface)
- **Features**: Monitor requests, inspect traffic, view logs

### Security Considerations

- **Free Plan Limitations**: ngrok free plan has rate limits and session timeouts
- **Public Access**: Anyone with the ngrok URL can access your service
- **HTTPS**: ngrok provides automatic HTTPS encryption
- **Session Management**: Free ngrok sessions expire after 2 hours of inactivity

### Production Deployment

For production use, consider:
- **Paid ngrok plans** for longer sessions and custom domains
- **Cloud deployment** (AWS, Google Cloud, Azure)
- **Reverse proxy** with proper SSL certificates
- **Authentication** to protect your API endpoints

## API Usage

### Endpoint: `/predict`

**Method:** POST

**Parameters:**
- `plant_type` (string): Type of plant (any plant type you have trained a model for)
- `file` (file): Image file to analyze

**Example using curl:**
```bash
curl -X POST "http://localhost:8000/predict" \
     -H "Content-Type: multipart/form-data" \
     -F "plant_type=tomato" \
     -F "file=@path/to/your/image.jpg"
```

**Response:**
```json
{
  "predicted_disease": "Tomato healthy",
  "confidence": 95.67,
  "status": "success"
}
```

## Port Configuration

- **Port 8501**: TensorFlow Serving gRPC endpoint
- **Port 8502**: TensorFlow Serving HTTP endpoint
- **Port 8000**: FastAPI application

## Model Structure

The service expects models to be organized in the following structure:
```
models/
├── {plant_name}_model/
│   └── 1/
│       ├── saved_model.pb
│       └── variables/
├── {another_plant}_model/
│   └── 1/
│       ├── saved_model.pb
│       └── variables/
└── ... (additional plant models)
```

**Naming Convention**: Use `{plant_name}_model` format (e.g., `apple_model`, `tomato_model`, `corn_model`)

**Directory Structure**: Each model should follow TensorFlow SavedModel format with version directory (typically `1/`)

## Development

### Local Development Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start TensorFlow Serving:
   ```bash
   tensorflow_model_server --model_config_file=models/model_config.config --port=8501 --rest_api_port=8502
   ```

3. Run the FastAPI application:
   ```bash
   python api_multi.py
   ```

## Architecture

- **TensorFlow Serving**: Handles model inference with high performance
- **FastAPI**: Provides REST API interface
- **Supervisor**: Manages multiple processes in the container
- **Docker**: Containerization for easy deployment

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Model Training

The machine learning models used in this service were trained using the following Kaggle notebook:

**Model Training Notebook**: [Plant Disease Classification - Ratio Tests and Best Graphs](https://www.kaggle.com/code/cjd001/ratio-tests-and-best-graphs)

This notebook contains the complete training pipeline, including:
- Data preprocessing and augmentation
- Model architecture design
- Training and validation procedures
- Model evaluation and comparison
- Model export for TensorFlow Serving

### Training Multiple Plant Types

To train models for different plant types:

1. **Separate Datasets**: Organize your data by plant type
2. **Individual Training**: Train a separate model for each plant type
3. **Model Export**: Export each model in TensorFlow SavedModel format
4. **Configuration Update**: Add new plant types to the model configuration file
5. **API Update**: Update the plant-to-model mapping in the API code

**Note**: Each plant type should have its own dedicated model for optimal performance and flexibility.

## Related Projects

**Mobile Application**: [Crop_Pulse_MobileApp](https://github.com/cd011/Crop_Pulse_MobileApp)

This Docker service powers the backend for the Crop Pulse mobile application, which provides a user-friendly interface for plant disease detection on mobile devices.

## Acknowledgments

- TensorFlow Serving team for the serving infrastructure
- FastAPI team for the web framework
- Plant disease dataset contributors

## License

This project is licensed under the **GNU General Public License v3.0 (GPL-3.0)**.

This license ensures that:
- ✅ **Open Source**: The source code remains open and accessible
- ✅ **Copyleft**: Any derivative works must also be open source
- ✅ **Non-Commercial Protection**: Derivative works cannot be made proprietary
- ✅ **Attribution**: Original authors must be credited

**Key Terms:**
- You can use, modify, and distribute this software
- Any derivative works must also be licensed under GPL-3.0
- You must include the original license and copyright notice
- Commercial use is allowed, but derivative works must remain open source

For more details, see the [GPL-3.0 License](https://www.gnu.org/licenses/gpl-3.0.en.html).