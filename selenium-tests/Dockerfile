FROM python:3.11-slim
WORKDIR /tests
RUN pip install --no-cache-dir selenium==4.15.0
COPY test_selenium.py .
CMD ["python", "test_selenium.py"]
