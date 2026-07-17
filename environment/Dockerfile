FROM python:latest

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5 pydantic

WORKDIR /app

COPY access.log /environment/access.log

CMD ["sleep", "infinity"]
