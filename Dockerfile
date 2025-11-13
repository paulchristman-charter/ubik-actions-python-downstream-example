FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the model script
COPY model.py /app/model.py

# Make script executable
RUN chmod +x /app/model.py

# Create /ubik directory for inputs/outputs
RUN mkdir -p /ubik

# Run the model
CMD ["python3", "/app/model.py"]
