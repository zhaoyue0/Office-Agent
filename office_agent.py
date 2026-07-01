"""Utilities for generating email summaries and Microsoft Teams reports."""

from __future__ import annotations

import re
from typing import Any


def _extract_key_points(body: str, max_points: int = 3) -> list[str]:
    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", body.strip()) if part.strip()]
    if sentences:
        return sentences[: max(1, max_points)]

    lines = [line.strip() for line in body.splitlines() if line.strip()]
    return lines[: max(1, max_points)]


def summarize_email(
    *,
    subject: str,
    body: str,
    sender: str | None = None,
    recipients: list[str] | None = None,
    sent_at: str | None = None,
    max_points: int = 3,
) -> dict[str, Any]:
    """Create a compact structured summary for an email."""

    safe_subject = subject.strip() if subject and subject.strip() else "(No subject)"
    key_points = _extract_key_points(body or "", max_points=max_points)

    return {
        "subject": safe_subject,
        "sender": sender or "Unknown sender",
        "recipients": recipients or [],
        "sent_at": sent_at or "Unknown time",
        "key_points": key_points,
    }


def generate_teams_message_report(email_summary: dict[str, Any]) -> str:
    """Convert an email summary into a Teams-friendly markdown message."""

    recipients = ", ".join(email_summary.get("recipients", [])) or "N/A"
    key_points = email_summary.get("key_points", [])
    bullets = "\n".join(f"- {point}" for point in key_points) if key_points else "- (No key points extracted)"

    return (
        "📧 **Email Summary Report**\n"
        f"**Subject:** {email_summary.get('subject', '(No subject)')}\n"
        f"**From:** {email_summary.get('sender', 'Unknown sender')}\n"
        f"**To:** {recipients}\n"
        f"**Sent:** {email_summary.get('sent_at', 'Unknown time')}\n"
        "**Summary:**\n"
        f"{bullets}"
    )
