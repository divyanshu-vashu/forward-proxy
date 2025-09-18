# ship_proxy/Dockerfile
FROM python:3.10-slim

WORKDIR /app

# This client has no external dependencies, but this is good practice
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

COPY src/ .

EXPOSE 8080

# The command will be overridden by docker-compose for easy configuration
CMD ["python", "client.py", "--offshore-host", "offshore_proxy"]