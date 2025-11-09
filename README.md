# AI 에이전트 프로젝트

확장성과 유지보수성을 고려하여 설계된 AI 에이전트 프로젝트입니다.

## 프로젝트 구조

- `src/`: 메인 소스 코드
  - `agent/`: 핵심 에이전트 로직
  - `tools/`: 에이전트가 호출할 수 있는 함수 (도구)
  - `config/`: 설정 관리
- `notebooks/`: 실험용 Jupyter Notebook
- `tests/`: 테스트 코드
- `.env.example`: 환경 변수 예시 파일
- `pyproject.toml`: 프로젝트 의존성 관리 파일

## 설치 및 설정

### 방법 1: `uv` 사용 (권장)

`uv`를 사용하면 가상 환경 생성과 의존성 설치를 한 번에 관리할 수 있습니다.

1.  **가상 환경 생성 및 활성화**
    ```bash
    # 가상 환경 생성
    uv venv
    
    # 가상 환경 활성화 (macOS/Linux)
    source .venv/bin/activate
    ```
    *(Windows에서는 `.venv\Scripts\activate` 명령어를 사용하세요.)*

2.  **의존성 설치**
    ```bash
    # uv를 사용하여 pyproject.toml에 정의된 의존성 설치
    uv pip install -e .[dev]
    ```
    * `-e .[dev]` 명령어는 프로젝트를 '편집 가능 모드'로 설치하고, `notebook`과 `pytest` 같은 개발용 라이브러리까지 함께 설치합니다.

### 방법 2: `venv` + `pip` 사용

`uv`가 없다면 파이썬 기본 기능으로도 설정할 수 있습니다.

1.  **가상 환경 생성 및 활성화**
    ```bash
    # 가상 환경 생성
    python -m venv .venv

    # 가상 환경 활성화 (macOS/Linux)
    source .venv/bin/activate
    ```

2.  **의존성 설치**
    ```bash
    # pip를 사용하여 의존성 설치
    pip install -e .[dev]
    ```

### 환경 변수 설정 (공통)

의존성 설치 후, OpenAI API 키를 설정해야 합니다.

1.  `.env.example` 파일을 `.env` 파일로 복사합니다.
    ```bash
    cp .env.example .env
    ```
2.  생성된 `.env` 파일을 열어 `YOUR_OPENAI_API_KEY_HERE` 부분을 자신의 API 키로 교체합니다.
    ```
    OPENAI_API_KEY="sk-..."
    ```

## 실행 방법

### 커맨드 라인 에이전트 실행

터미널에서 다음 명령어를 입력하여 에이전트와 대화를 시작할 수 있습니다.

```bash
python -m src.main

PYTHONIOENCODING=utf-8 python -m src.main (한글 실행시)
```

### 기존 노트북 실행

프로토타입으로 사용했던 Jupyter Notebook을 실행할 수도 있습니다.

```bash
# dev 의존성이 설치되어 있는지 확인하세요.
jupyter notebook notebooks/01_initial_prototype.ipynb
```
