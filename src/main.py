from src.agent.core import Agent

def main():
    """AI Agent CLI를 실행하는 메인 함수"""
    print("AI Agent가 초기화되었습니다. 대화를 시작하세요. (종료: 'quit' 또는 'q')")
    agent = Agent(system_prompt="You are a helpful assistant who can check the weather.")
    
    while True:
        try:
            message = input("You: ")
            if message.lower() in ["quit", "q"]:
                print("AI 에이전트를 종료합니다.")
                break
            agent.start_chat(message)
        except (KeyboardInterrupt, EOFError):
            print("\nAI 에이전트를 종료합니다.")
            break

if __name__ == "__main__":
    main()

