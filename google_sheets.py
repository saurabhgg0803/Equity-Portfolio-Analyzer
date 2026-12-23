import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Read-only permission
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets.readonly"
]

SPREADSHEET_ID = "1AWfr6GLEnI8DDPW4mEWuJpui1l_HfScRCv0E8HPrBRU"

RANGE_NAME = "stocks!A1:Z1000"


def get_credentials():

    creds = None

    # Load previously saved authentication
    if os.path.exists("token.json"):

        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    # Authenticate if necessary
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:

            creds.refresh(Request())

        else:

            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        # Save authentication for subsequent runs
        with open("token.json", "w") as token:

            token.write(creds.to_json())

    return creds


def fetch_google_data():

    creds = get_credentials()

    service = build(
        "sheets",
        "v4",
        credentials=creds
    )

    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range=RANGE_NAME
    ).execute()

    values = result.get("values", [])

    return values


if __name__ == "__main__":

    portfolio = fetch_google_data()

    for row in portfolio:
        print(row)
