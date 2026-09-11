# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file first to leverage Docker cache
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
# Use --no-cache-dir to reduce image size
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code into the container
COPY src/ ./src/

# Define the entrypoint for the container
# This makes the container behave like an executable
ENTRYPOINT ["python", "src/train.py"]

# Default command (can be overridden at runtime)
# Here, we set default help flag if no args provided
CMD ["--help"]
