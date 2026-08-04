FROM python:3.14
WORKDIR /apps/agile-metrics
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "-m", "src.pipeline"]