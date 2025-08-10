from fastapi import FastAPI, File, UploadFile, HTTPException
from PIL import Image
import numpy as np
import requests
import uvicorn
import time
from urllib3.exceptions import ConnectionError
import logging
from fastapi.middleware.cors import CORSMiddleware

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load class names for each plant type
class_names = {
    "apple_model": ["Apple scab",
                    "Cedar apple rust",
                    "Apple black rot", 
                    "Apple healthy"],
    "bell_pepper_model": ["Bell pepper bacterial spot",
                        "Bell pepper healthy"],
    "cherry_model":["Cherry powdery mildew",
                    "Cherry healthy"],
    "corn_model": ["Corn gray leaf spot", 
                   "Corn common rust", 
                   "Corn northern leaf blight", 
                   "Corn healthy"],
    "grape_model": ["Grape black rot",
                    "Grape esca (Black measles)",
                    "Grape leaf blight (Isariopsis leaf spot)", 
                    "Grape healthy"],
    "peach_model": ["Peach bacterial spot",
                    "Peach healthy"],
    "potato_model": ["Potato early blight",
                    "Potato late blight",
                    "Potato healthy"],
    "strawberry_model": ["Strawberry leaf scorch",
                    "Strawberry healthy"],
    "tomato_model": ["Tomato bacterial spot",
                    "Tomato early blight",
                    "Tomato late blight",
                    "Tomato leaf mold",
                    "Tomato septoria leaf spot",
                    "Tomato spider mites",
                    "Tomato target spot",
                    "Tomato yellow leaf curl virus",
                    "Tomato mosaic virus",
                    "Tomato healthy"]
}

# Mapping plant type to model name
plant_to_model = {
    "apple": "apple_model",
    "bell_pepper": "bell_pepper_model",
    "cherry": "cherry_model",
    "corn": "corn_model",
    "grape": "grape_model",
    "peach": "peach_model",
    "potato": "potato_model",
    "strawberry": "strawberry_model",
    "tomato": "tomato_model"
}

async def wait_for_tensorflow_serving(max_retries=5, delay=2):
    """Wait for TensorFlow Serving to become available"""
    for i in range(max_retries):
        try:
            # Try to connect to TF Serving HTTP endpoint
            response = requests.get("http://localhost:8502/v1/models/apple_model")
            if response.status_code == 200:
                logger.info("TensorFlow Serving is ready")
                return True
        except requests.exceptions.ConnectionError:
            logger.info(f"Waiting for TensorFlow Serving... Attempt {i+1}/{max_retries}")
            time.sleep(delay)
    return False

@app.on_event("startup")
async def startup_event():
    """Run when the API server starts"""
    if not await wait_for_tensorflow_serving():
        logger.error("Failed to connect to TensorFlow Serving")
        raise RuntimeError("Could not connect to TensorFlow Serving")

@app.post("/predict")
async def predict(plant_type: str, file: UploadFile = File(...)):
    try:
        # Get the model name from the plant_to_model dictionary
        model_name = plant_to_model.get(plant_type)

        if not model_name:
            raise HTTPException(status_code=400, detail="Unsupported plant type")

        # Use the HTTP port (8502)
        url = f"http://localhost:8502/v1/models/{model_name}:predict"

        # Prepare the image for prediction
        image = Image.open(file.file)
        image = image.resize((224, 224))  # Adjust size as per your model's requirements
        image_array = np.array(image) / 255.0
        image_array = np.expand_dims(image_array, axis=0).tolist()  # Convert to list for JSON

        # Send request to TensorFlow Serving with timeout
        response = requests.post(url, json={"instances": image_array}, timeout=30)
        
        # Check response status
        if response.status_code != 200:
            logger.error(f"TF Serving error: {response.text}")
            raise HTTPException(status_code=response.status_code, 
                              detail=f"Model prediction failed: {response.text}")

        prediction = response.json()
        predicted_class_index = np.argmax(prediction['predictions'][0])
        confidence = round(100 * prediction['predictions'][0][predicted_class_index], 2)

        # Get the predicted class name
        predicted_class_name = class_names[model_name][predicted_class_index]
        
        return {
            "predicted_disease": predicted_class_name, 
            "confidence": confidence,
            "status": "success"
        }

    except requests.exceptions.ConnectionError as e:
        logger.error(f"Connection error: {str(e)}")
        raise HTTPException(status_code=503, 
                          detail="Could not connect to model server")
    except requests.exceptions.Timeout as e:
        logger.error(f"Timeout error: {str(e)}")
        raise HTTPException(status_code=504, 
                          detail="Request to model server timed out")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, 
                          detail=f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)