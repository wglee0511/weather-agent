import openai
from src.config import settings
from src.tools.registry import TOOLS

# API 키가 설정되지 않았을 경우를 대비하여 초기화 시점에 확인
if not settings.OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY가 설정되지 않았습니다. .env 파일을 확인해주세요.")

client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

def call_ai(messages: list) -> openai.types.chat.ChatCompletionMessage:
    """OpenAI API를 호출하고 응답 메시지를 반환합니다."""
    
    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
    )
    return response.choices[0].message
