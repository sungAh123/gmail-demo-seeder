# Gmail Demo Seeder

Gmail API를 활용하여 실제 Gmail 계정의 받은편지함에 가상 이메일 데이터를 생성하는 Python 도구입니다.

이메일 요약 서비스, Gmail API 연동 프로젝트 및 이메일 자동화 기능을 개발할 때 테스트 데이터를 손쉽게 구성할 수 있도록 제작했습니다.

## 주요 기능

- Gmail 받은편지함에 가상 이메일 삽입
- 발신자, 제목, 본문 등 이메일 정보 직접 설정
- 이메일 날짜 지정 및 분산 생성
- 읽지 않음 상태로 이메일 삽입
- 실제 외부 이메일 발송 없이 테스트 데이터 생성
- Gmail API를 사용하는 프로젝트에서 재사용 가능
- JSON 파일을 이용한 이메일 데이터 관리

## 기술 스택

- Python 3
- Gmail API
- Google OAuth 2.0
- Google API Python Client

## 프로젝트 구조

```text
gmail-demo-seeder/
├── seed_demo_emails.py
├── config.example.json
├── config.json
├── credentials.json
├── token.json
├── data/
│   ├── emails.example.json
│   └── emails.json
├── requirements.txt
├── .gitignore
└── README.md
```

| 파일 | 설명 |
|---|---|
| `seed_demo_emails.py` | 이메일 생성 및 Gmail API 연동 코드 |
| `config.example.json` | 계정 설정 예시 |
| `config.json` | 실제 Gmail 계정 설정 |
| `credentials.json` | Google OAuth 클라이언트 인증 정보 |
| `token.json` | OAuth 인증 후 자동 생성되는 토큰 |
| `emails.example.json` | 이메일 데이터 예시 |
| `emails.json` | 실제 테스트에 사용할 이메일 데이터 |
| `requirements.txt` | Python 패키지 목록 |

※ `config.json`, `credentials.json`, `token.json`, `data/emails.json`은 GitHub에 업로드하지 않습니다.

## 실행 환경

- Python 3.10 이상 권장
- Google 계정
- Google Cloud 프로젝트
- Gmail API 활성화
- OAuth 2.0 클라이언트 ID

## 설치 방법

### 1. 저장소 복제

```bash
git clone https://github.com/본인계정/gmail-demo-seeder.git
cd gmail-demo-seeder
```

### 2. 가상환경 생성

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. 라이브러리 설치

```bash
pip install -r requirements.txt
```

### 4. 설정 파일 준비

예시 파일을 복사하여 실제 설정 파일을 생성합니다.

Windows:

```bash
copy config.example.json config.json
copy data\emails.example.json data\emails.json
```

macOS / Linux:

```bash
cp config.example.json config.json
cp data/emails.example.json data/emails.json
```

`config.json`에 테스트용 Gmail 계정 주소를 입력합니다.
`emails.json`에는 생성할 가상 이메일 데이터를 작성합니다.

### 5. Google API 설정

1. [Google Cloud Console](https://console.cloud.google.com/)에 접속합니다.
2. Google Cloud 프로젝트를 생성합니다.
3. Gmail API를 활성화합니다.
4. OAuth 동의 화면을 설정합니다.
5. OAuth 클라이언트 ID를 생성합니다.
   - 애플리케이션 유형: Desktop app
6. 다운로드한 JSON 파일을 `credentials.json`으로 저장합니다.

OAuth 인증 범위:

```text
https://www.googleapis.com/auth/gmail.insert
```

개발 및 테스트 목적으로 사용하는 경우 OAuth 동의 화면의 테스트 사용자에 사용할 Gmail 계정을 추가합니다.

## 사용 방법

```bash
python seed_demo_emails.py
```

최초 실행 시 브라우저에서 Google 계정 인증이 진행됩니다.

인증이 완료되면 `token.json`이 자동으로 생성되며, 지정된 Gmail 계정의 받은편지함에 가상 이메일이 삽입됩니다.

## 이메일 데이터 구성

이메일 데이터는 `data/emails.json`에서 JSON 형식으로 관리합니다.

예시:

```json
[
  {
    "sender": "김민수",
    "sender_email": "minsu.kim@example.com",
    "subject": "팀 프로젝트 회의록 공유",
    "body": "오늘 회의에서 결정한 내용을 공유합니다.",
    "days_ago": 1
  }
]
```

| 필드 | 설명 |
|---|---|
| `sender` | 보내는 사람 이름 |
| `sender_email` | 보내는 사람 이메일 주소 |
| `subject` | 이메일 제목 |
| `body` | 이메일 본문 |
| `days_ago` | 현재 날짜를 기준으로 며칠 전의 이메일인지 지정 |

`days_ago` 설정 예시:

- `0`: 오늘 날짜
- `1`: 어제
- `7`: 7일 전

이 값을 이용해 이메일 발송 날짜를 자동으로 설정합니다.

## 작동 방식

1. Google OAuth 2.0을 이용하여 Gmail API 인증을 진행합니다.
2. JSON 파일에서 이메일 데이터와 계정 설정을 읽어옵니다.
3. Python 스크립트에서 이메일 메시지를 구성합니다.
4. 이메일을 MIME 형식으로 변환합니다.
5. Gmail API의 `users.messages.insert`를 호출합니다.
6. 지정한 Gmail 계정의 받은편지함에 이메일이 삽입됩니다.

※ 실제 이메일을 보내는 것이 아니라, Gmail 받은편지함에 테스트용 이메일을 직접 추가하는 방식입니다.

## 보안 및 주의사항

- `credentials.json`과 `token.json`은 GitHub에 업로드하지 않습니다.
- 실제 계정 정보가 포함된 `config.json`은 GitHub에 업로드하지 않습니다.
- 개인 정보나 민감한 이메일 데이터를 사용하지 않습니다.
- 스크립트를 반복 실행하면 중복 데이터가 생성될 수 있습니다.
- 테스트 전용 Gmail 계정을 사용하는 것을 권장합니다.
- Gmail API 사용량 및 Google OAuth 정책을 확인해야 합니다.