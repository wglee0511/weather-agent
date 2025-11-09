import os
from dotenv import load_dotenv

# .env 파일이 존재하면 해당 파일에서 환경 변수를 로드합니다.
# 프로젝트 루트 디렉토리에 .env 파일을 위치시켜 주세요.
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o-mini"
