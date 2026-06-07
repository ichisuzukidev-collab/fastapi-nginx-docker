FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

# ⚠️ 一番最後のCMD行を消すか、以下のように#でコメントアウトします
# CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]