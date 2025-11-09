from src.tools import weather

# 실제 애플리케이션에서는 `tools` 모듈을 동적으로 검사하여
# 이 목록과 맵을 자동으로 생성할 수 있습니다.
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "A function to get the weather of a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The name of the city to get the weather of.",
                    }
                },
                "required": ["city"],
            },
        },
    }
]

FUNCTION_MAP = {
    "get_weather": weather.get_weather,
}
