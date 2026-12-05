# installing python + uv
FROM python:3.14.4-slim-bookworm
COPY --from=docker.io/astral/uv:latest /uv /uvx /bin

WORKDIR /usr/src/fastapi_course_app

COPY requirements.txt .

# init & run via uv
RUN uv init . --python 3.14.4 && uv python pin 3.14.4 && uv sync && uv add -r requirements.txt

# copy all contents after installing deps
COPY . .

CMD ["uv", "run", "gunicorn", "-w", "4", "-k", "asgi", "main:app", "--bind", "0.0.0.0:8000"]
