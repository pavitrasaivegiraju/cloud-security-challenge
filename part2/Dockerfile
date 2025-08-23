# Minimal pinned base image
FROM python:3.12-slim

# Create unprivileged user
RUN useradd -m -u 10001 appuser

# Set working directory
WORKDIR /app

# Install runtime dependencies only
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy app source
COPY app.py /app/

# Harden: run as non-root
USER 10001:10001

# Expose the service port (documentation only)
EXPOSE 8080

# Command (Gunicorn for production-like run)
CMD ["gunicorn", "-b", "0.0.0.0:8080", "app:app"]
