import email

def summarize_email(email_content):
    # Parse the email content
    msg = email.message_from_string(email_content)

    # Extract person details
    sender = msg.get("From")
    recipient = msg.get("To")
    subject = msg.get("Subject")

    # Extract the email body
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == 'text/plain':
                payload = part.get_payload(decode=False) # Get as string
                if isinstance(payload, str):
                    body = payload
                    break
    else:
        payload = msg.get_payload(decode=False)
        if isinstance(payload, str):
            body = payload

    # Generate a simple summary (first 3 sentences)
    sentences = body.strip().split('.')
    # Filter out empty strings that can result from the split
    sentences = [s.strip() for s in sentences if s.strip()]
    summary = ". ".join(sentences[:3])
    if summary and not summary.endswith('.'):
        summary += "."

    return {
        "from": sender,
        "to": recipient,
        "subject": subject,
        "summary": summary,
    }

if __name__ == "__main__":
    import sys
    import json

    print("Please paste your email content below. Press Ctrl+Z and then Enter on Windows to finish:")
    email_content = sys.stdin.read()
    summary_data = summarize_email(email_content)
    print(json.dumps(summary_data, indent=2))
