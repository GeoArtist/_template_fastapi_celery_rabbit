# -------------------------
# Stage 1: builder - install uv only
# -------------------------
FROM python:3.13-slim AS builder
WORKDIR /app

COPY pyproject.toml uv.lock* ./

# install Astral uv tool and install dependencies
RUN pip install --no-cache-dir uv \
    && uv sync --locked


RUN uv sync --locked




FROM python:3.13-slim AS runtime
WORKDIR /app

# copy virtual environment created by packages stage
COPY --from=builder /app/.venv /app/.venv

# copy application source
COPY src ./src

# --- permissions ---
RUN useradd --create-home --shell /bin/bash appuser
RUN chown -R appuser:appuser /app
USER appuser

ENV PYTHONUNBUFFERED=1
ENV VIRTUAL_ENV=/app/.venv
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

# expose dynamic port (will use .env)

EXPOSE ${API_PORT}

# CMD reads env vars
CMD ["sh", "-c", "uvicorn src.api.main:app --host ${API_HOST} --port ${API_PORT}"]
