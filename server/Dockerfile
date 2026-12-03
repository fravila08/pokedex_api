FROM python:3.15.2-slim-trixie

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

RUN python manage.py collectstatic --noinput

# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"] DJANGO SERVER
# CMD ["python", "manage.py", "migrate", "&&", "gunicorn", "p

CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && gunicorn pokedex_proj.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2"]
