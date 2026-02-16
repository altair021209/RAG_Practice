#베이스 이미지 설정
FROM python:3.11-slim

#컨테이너의 작업 dir 생성
WORKDIR /app

#현재 dir 의 requirements.txt -> 컨테이너의 현재 위치(/app) 로 복사
COPY ./requirements.txt .

RUN pip install -r requirements.txt


#현재 위치(backend)의 모든 파일들 -> 컨테이너의 현재 위치(/app/backend)
COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080", "--reload"]
