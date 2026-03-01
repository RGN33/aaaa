FROM python:3.10-slim
RUN apt-get update && apt-get install -y ffmpeg curl && apt-get clean
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# إنشاء مجلد للتحميلات لتجنب أخطاء الصلاحيات
RUN mkdir downloads && chmod 777 downloads
EXPOSE 7860
CMD ["streamlit", "run", "app.py", "--server.port", "7860", "--server.address", "0.0.0.0"]
