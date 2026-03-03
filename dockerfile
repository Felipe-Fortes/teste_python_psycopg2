FROM python:latest

ADD main.py .
ADD python_to_postgres.py .

RUN pip install requests beautifulsoup4 pg8000

ENV DB_HOST=host.docker.internal

CMD ["sh", "-c", "python ./main.py && python ./python_to_postgres.py"]
