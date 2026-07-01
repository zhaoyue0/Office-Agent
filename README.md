# Office-Agent

Minimal email summarizer and Microsoft Teams message report generator.

## Usage

```python
from office_agent import summarize_email, generate_teams_message_report

summary = summarize_email(
    subject="Weekly status",
    body="Delivery is on schedule. QA starts Thursday. Risk: dependency upgrade.",
    sender="manager@example.com",
    recipients=["team@example.com"],
    sent_at="2026-07-01 11:00",
)

teams_message = generate_teams_message_report(summary)
print(teams_message)
```