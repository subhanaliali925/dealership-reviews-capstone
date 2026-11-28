FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY server/ /app/
RUN pip install --no-cache-dir -r requirements.txt \
 && python manage.py migrate \
 && python manage.py seed_data
EXPOSE 8000
CMD ["sh", "-c", "gunicorn sitecfg.wsgi:application --bind 0.0.0.0:${PORT:-8000}"]
