# 1. Base Python image
FROM python:3.12-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy dependencies first
COPY requirements.txt .

# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application files
COPY . .

# 6. Document the application port
EXPOSE 5000

# 7. Start Flask
CMD ["python", "app.py"]
