FROM python:3.8-slim
WORKDIR /count
COPY count.py .
RUN pip install flask redis 
COPY . .
EXPOSE 5002
CMD ["python", "count.py"]


