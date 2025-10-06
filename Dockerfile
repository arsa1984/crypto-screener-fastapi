# -------------------------------
# 1️⃣ Base Image
# -------------------------------
FROM python:3.12-slim

# -------------------------------
# 2️⃣ Set working directory
# -------------------------------
WORKDIR /app

# -------------------------------
# 3️⃣ Copy project files
# -------------------------------
COPY . /app

# -------------------------------
# 4️⃣ Install dependencies
# -------------------------------
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# -------------------------------
# 5️⃣ Expose port (8012)
# -------------------------------
EXPOSE 8012

# -------------------------------
# 6️⃣ Run FastAPI app with Uvicorn
# -------------------------------
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8012"]
