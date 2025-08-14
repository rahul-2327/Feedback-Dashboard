# Use official Python image
FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project files
COPY Customer_Feedback_System /app/Customer_Feedback_System

# Collect static files (if needed)
# RUN python Customer_Feedback_System/manage.py collectstatic --noinput

# Expose port 8000
EXPOSE 8000

# Start server
CMD ["python", "Customer_Feedback_System/manage.py", "runserver", "0.0.0.0:8000"]
