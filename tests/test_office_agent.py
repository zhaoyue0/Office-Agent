import unittest

from office_agent import generate_teams_message_report, summarize_email


class OfficeAgentTests(unittest.TestCase):
    def test_summarize_email_extracts_key_points(self):
        summary = summarize_email(
            subject="Project Update",
            body="We shipped v1.2 today. Customer feedback is positive. Next step is hardening monitoring.",
            sender="owner@example.com",
            recipients=["team@example.com"],
            sent_at="2026-07-01 09:00",
            max_points=2,
        )

        self.assertEqual(summary["subject"], "Project Update")
        self.assertEqual(
            summary["key_points"],
            ["We shipped v1.2 today.", "Customer feedback is positive."],
        )

    def test_generate_teams_message_report_formats_summary(self):
        summary = {
            "subject": "Daily Standup",
            "sender": "lead@example.com",
            "recipients": ["eng@example.com", "pm@example.com"],
            "sent_at": "2026-07-01 10:00",
            "key_points": ["Blocked on API contract.", "Demo at 4 PM."],
        }

        report = generate_teams_message_report(summary)

        self.assertIn("📧 **Email Summary Report**", report)
        self.assertIn("**Subject:** Daily Standup", report)
        self.assertIn("**To:** eng@example.com, pm@example.com", report)
        self.assertIn("- Blocked on API contract.", report)

    def test_summarize_email_uses_fallback_values(self):
        summary = summarize_email(subject=" ", body="  ")
        report = generate_teams_message_report(summary)

        self.assertEqual(summary["subject"], "(No subject)")
        self.assertEqual(summary["sender"], "Unknown sender")
        self.assertIn("- (No key points extracted)", report)


if __name__ == "__main__":
    unittest.main()
