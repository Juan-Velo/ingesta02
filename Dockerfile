FROM python:3.11-slim
WORKDIR /programas/ingesta
RUN pip3 install pandas boto3 mysql-connector-python
COPY . .
CMD ["python3", "ingesta.py"]
