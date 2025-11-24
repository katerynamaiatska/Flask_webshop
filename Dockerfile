# створюємо образ всередині Докер, на якому працюватиме Flask
FROM python:3.11-slim

# встановлюємо робочу директорію
WORKDIR /app 

# Копіюємо залежності та встановлюємо їх
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо код у контейнер
COPY app.py .
COPY .env .

# Відкриваємо порт всередині контейнера 
EXPOSE 5000

# команда заупуску контейнера
CMD ["python", "app.py"]