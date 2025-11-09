import json
from openai.types.chat import ChatCompletionMessage

from src.agent import llm_handler
from src.tools.registry import FUNCTION_MAP

class Agent:
    def __init__(self, system_prompt: str = "You are a helpful assistant."):
        self.messages = [{"role": "system", "content": system_prompt}]

    def _process_ai_response(self, message: ChatCompletionMessage):
        """AI의 응답을 처리하고, 필요한 경우 도구를 호출합니다."""
        # tool_calls가 None이 아닐 경우에만 메시지를 추가하도록 수정
        if message.tool_calls:
            self.messages.append(message)  # 어시스턴트의 응답을 기록에 추가
            self._handle_tool_calls(message.tool_calls)
        else:
            self.messages.append(message)
            print(f"AI: {message.content}")

    def _handle_tool_calls(self, tool_calls):
        """도구 호출을 실행하고 결과를 메시지 기록에 추가합니다."""
        for tool_call in tool_calls:
            function_name = tool_call.function.name
            arguments_str = tool_call.function.arguments
            print(f"Calling function: {function_name} with {arguments_str}")

            try:
                arguments = json.loads(arguments_str)
            except json.JSONDecodeError:
                print(f"Error: Could not decode arguments for {function_name}")
                arguments = {}

            function_to_run = FUNCTION_MAP.get(function_name)
            if not function_to_run:
                print(f"Error: Function {function_name} not found.")
                continue

            result = function_to_run(**arguments)
            print(f"Ran {function_name} for a result of: {result}")

            self.messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": function_name,
                    "content": str(result),  # 결과를 문자열로 변환
                }
            )
        
        # 도구 호출 결과를 바탕으로 다시 AI를 호출하여 사용자에게 최종 답변 생성
        ai_response = llm_handler.call_ai(self.messages)
        self._process_ai_response(ai_response)

    def start_chat(self, user_message: str):
        """사용자 메시지로 대화를 시작합니다."""
        print(f"User: {user_message}")
        self.messages.append({"role": "user", "content": user_message})
        ai_response = llm_handler.call_ai(self.messages)
        self._process_ai_response(ai_response)
