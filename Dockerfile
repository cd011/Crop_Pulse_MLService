# Use TensorFlow Serving as base image
FROM tensorflow/serving

# Install Python and required packages
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Install required Python packages
COPY requirements.txt /app/requirements.txt
RUN pip3 install -r /app/requirements.txt

# Copy your API code
COPY api_multi.py /app/api_multi.py

# Copy your model config
COPY model_config.config /models/model_config.config

# Copy all model directories
COPY models/apple_model /models/apple_model
COPY models/bell_pepper_model /models/bell_pepper_model
COPY models/cherry_model /models/cherry_model
COPY models/corn_model /models/corn_model
COPY models/grape_model /models/grape_model
COPY models/peach_model /models/peach_model
COPY models/potato_model /models/potato_model
COPY models/strawberry_model /models/strawberry_model
COPY models/tomato_model /models/tomato_model

# Create a startup script
COPY start_services.sh /app/start_services.sh
RUN chmod +x /app/start_services.sh

# Expose ports for all services
EXPOSE 8501
EXPOSE 8502
EXPOSE 8000

# Set the startup script as the entry point
ENTRYPOINT ["/app/start_services.sh"]