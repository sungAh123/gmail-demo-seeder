# Gmail Demo Seeder

Gmail API를 활용하여 실제 Gmail 계정의 받은편지함에 가상 이메일 데이터를 생성하는 Python 도구입니다.

이메일 요약 서비스, Gmail API 연동 프로젝트 및 이메일 자동화 기능을 개발할 때 테스트 데이터를 손쉽게 구성할 수 있도록 제작했습니다.

## 주요 기능

- Gmail 받은편지함에 가상 이메일 삽입
- 발신자, 제목, 본문 등 이메일 정보 직접 설정
- 이메일 날짜 지정 및 분산 생성
- 읽음 / 읽지 않음 상태 설정
- 실제 외부 이메일 발송 없이 테스트 데이터 생성
- Gmail API를 사용하는 프로젝트에서 재사용 가능

## 기술 스택

- Python 3
- Gmail API
- Google OAuth 2.0
- Google API Python Client

## 프로젝트 구조

```text
gmail-demo-seeder/
├── seed_demo_emails.py
├── credentials.json.example
├── requirements.txt
├── .gitignore
├── README.md
└── LICENSE
```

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

### 4. Google API 설정

1. [Google Cloud Console](https://console.cloud.google.com/)에 접속합니다.
2. 프로젝트를 생성합니다.
3. Gmail API를 활성화합니다.
4. OAuth 동의 화면을 설정합니다.
5. OAuth 클라이언트 ID를 생성합니다.
6. 다운로드한 JSON 파일을 `credentials.json`으로 저장합니다.

OAuth 인증 범위:

```text
https://www.googleapis.com/auth/gmail.insert
```

## 사용 방법

```bash
python seed_demo_emails.py
```

최초 실행 시 브라우저에서 Google 계정 인증이 진행됩니다.

인증이 완료되면 지정된 Gmail 계정의 받은편지함에 가상 이메일이 삽입됩니다.

## 이메일 데이터 구성 예시

| 발신자              | 제목                    | 분류      |
| ------------------- | ----------------------- | --------- |
| 김민수              | 팀 프로젝트 회의록 공유 | 프로젝트  |
| 박지현 교수님       | 과제 제출 기한 안내     | 학업      |
| 컴퓨터공학과 사무실 | 기말고사 일정 안내      | 학교 공지 |
| 이서연              | 발표 자료 검토 요청     | 프로젝트  |
| 학생지원팀          | 장학금 신청 안내        | 학교 공지 |

## 작동 방식

1. Google OAuth 2.0을 이용하여 Gmail API 인증을 진행합니다.
2. Python 스크립트에서 이메일 데이터를 구성합니다.
3. 이메일을 MIME 형식으로 변환합니다.
4. Gmail API의 `users.messages.insert`를 호출합니다.
5. 지정한 Gmail 계정의 받은편지함에 이메일이 삽입됩니다.

※ 실제 외부 이메일을 발송하는 방식이 아닙니다.

## 보안 및 주의사항

- `credentials.json`과 `token.json`은 GitHub에 업로드하지 않습니다.
- 테스트 전용 Gmail 계정을 사용하는 것을 권장합니다.
- 실제 개인정보나 민감한 이메일 데이터를 사용하지 않습니다.
- 스크립트를 반복 실행하면 중복 데이터가 생성될 수 있습니다.
- Gmail API 사용량 및 Google OAuth 정책을 확인해야 합니다.
