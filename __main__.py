import pandas as pd
import os
import datetime
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

CSV_FILE = "input.csv"
CREDENTIALS_FILE = "credentials.json" #this needs to be downloaded from google cloud
TOKEN_FILE = "token.json"
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]
SUBJECT = "Your email subject"
EMAIL_BODY = """
Your email body
"""
ATTACHMENTS = ['cover_letter.rtf', 'cv.pdf', 'ref1.jpg', 'ref2.jpg'] #my personal attachments

def authenticate_gmail():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    return build('gmail', 'v1', credentials=creds)

def create_message(recipient, subject, body, attachments):
    message = MIMEMultipart()
    message['to'] = recipient
    message['subject'] = subject
    message.attach(MIMEText(body, 'plain'))
    
    for file_path in attachments:
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header('Content-Disposition', f"attachment; filename= {os.path.basename(file_path)}")
            message.attach(part)
    
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    return {'raw': raw}

def send_gmail_email(service, recipient, subject, body, attachments):
    try:
        message = create_message(recipient, subject, body, attachments)
        service.users().messages().send(userId='me', body=message).execute()
        print(f"Email sent to {recipient}")
        return True
    except HttpError as error:
        print(f"Error sending to {recipient}: {error}")
        return False

def main():
    service = authenticate_gmail()
    df = pd.read_csv(CSV_FILE)
    if 'Last Emailed' not in df.columns:
        df['Last Emailed'] = pd.NA
    
    today = datetime.date.today().isoformat()
    for index, row in df.iterrows():
        email = row['Email'].strip() if pd.notna(row['Email']) else ''
        if email:
            success = send_gmail_email(service, email, SUBJECT, EMAIL_BODY, ATTACHMENTS)
            if success:
                df.at[index, 'Last Emailed'] = today
    
    df.to_csv(CSV_FILE, index=False)
    

if __name__ == "__main__":
    main()