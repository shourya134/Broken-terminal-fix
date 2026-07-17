FROM python:latest

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5 pydantic

WORKDIR /app

COPY environment/access.log /environment/access.log
COPY solution/solve.py /app/solve.py
COPY tests /app/tests

CMD ["python", "/app/solve.py"]
