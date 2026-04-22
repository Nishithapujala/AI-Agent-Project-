import os
import json
import smtplib
import pandas as pd
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()


@tool
def search_web(query: str) -> str:
    """Search the web for current information using Serper API."""
    api_key = os.getenv("SERPER_API_KEY")
    if not api_key:
        return "Error: SERPER_API_KEY not set in .env file"

    url = "https://google.serper.dev/search"
    headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}
    payload = {"q": query, "num": 5}

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    results = []
    for item in data.get("organic", [])[:5]:
        results.append(f"- {item['title']}: {item['snippet']}")

    return "\n".join(results) if results else "No results found."


@tool
def read_csv(filepath: str) -> str:
    """Read and analyze a CSV file. Returns statistics and a preview."""
    if not os.path.exists(filepath):
        return f"Error: File '{filepath}' not found."

    df = pd.read_csv(filepath)

    summary = []
    summary.append(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    summary.append(f"Columns: {', '.join(df.columns.tolist())}")
    summary.append(f"\nFirst 5 rows:\n{df.head().to_string()}")
    summary.append(f"\nStatistics:\n{df.describe().to_string()}")

    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        summary.append(f"\n{col} - Total: {df[col].sum():.2f}, Mean: {df[col].mean():.2f}")

    return "\n".join(summary)


@tool
def write_and_run_code(code: str) -> str:
    """Write Python code to a file and execute it. Returns the output."""
    filepath = "/tmp/agent_script.py"
    with open(filepath, "w") as f:
        f.write(code)

    import subprocess
    result = subprocess.run(
        ["python3", filepath],
        capture_output=True,
        text=True,
        timeout=30
    )

    output = result.stdout if result.stdout else ""
    errors = result.stderr if result.stderr else ""

    if errors:
        return f"Output:\n{output}\nErrors:\n{errors}"
    return f"Output:\n{output}"


@tool
def send_email(subject: str, body: str) -> str:
    """Send an email with the given subject and body using Gmail SMTP."""
    sender = os.getenv("EMAIL_SENDER")
    recipient = os.getenv("EMAIL_RECIPIENT")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not all([sender, recipient, app_password]):
        return (
            "Email not sent — missing credentials.\n"
            "To enable email:\n"
            "1. Go to Google Account > Security > 2-Step Verification\n"
            "2. Under 'App passwords', generate one for 'Mail'\n"
            "3. Add GMAIL_APP_PASSWORD=your-16-char-password to .env\n\n"
            f"Would have sent:\nSubject: {subject}\n\n{body}"
        )

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender, app_password)
        server.send_message(msg)

    return f"Email sent successfully to {recipient}!"
