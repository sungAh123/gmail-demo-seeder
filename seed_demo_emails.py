import base64
import json
from datetime import datetime, timedelta
from email.message import EmailMessage
from email.utils import format_datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

config = json.loads(
    Path("config.json").read_text(encoding="utf-8")
)

SCOPES = [
    "https://www.googleapis.com/auth/gmail.insert",
]

ACCOUNT = config["account"]
KST = ZoneInfo("Asia/Seoul")

EMAILS = json.loads(
    Path("data/emails.json").read_text(encoding="utf-8")
)


def get_service():
    creds = None
    token_path = Path("token.json")

    if token_path.exists():
        creds = Credentials.from_authorized_user_file(
            str(token_path), SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        token_path.write_text(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def insert_email(service, data):
    sender = data["sender"]
    sender_email = data["sender_email"]
    subject = data["subject"]
    body = data["body"]
    days_ago = data["days_ago"]

    message = EmailMessage()
    message["To"] = ACCOUNT
    message["From"] = f"{sender} <{sender_email}>"
    message["Subject"] = f"[DEMO] {subject}"

    sent_date = datetime.now(KST) - timedelta(
        days=days_ago,
        hours=days_ago % 5
    )
    message["Date"] = format_datetime(sent_date)

    message.set_content(body)

    raw = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    result = service.users().messages().insert(
        userId="me",
        body={
            "raw": raw,
            "labelIds": ["INBOX", "UNREAD"]
        },
        internalDateSource="dateHeader"
    ).execute()

    print(f"생성 완료: {subject} ({result['id']})")


def main():
    service = get_service()

    for data in EMAILS:
        insert_email(service, data)

    print(f"\\n총 {len(EMAILS)}개 이메일 생성 완료")


if __name__ == "__main__":
    main()