import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import alert_monitor


class AlertCooldownTests(unittest.TestCase):
    @patch('alert_monitor.datetime')
    def test_rule_is_in_cooldown_with_database_timezone(self, datetime_mock):
        now = datetime(2026, 12, 11, 14, 19, 52, tzinfo=timezone.utc)
        datetime_mock.now.return_value = now

        result = alert_monitor._is_in_cooldown(
            now - timedelta(minutes=1),
            cooldown_minutes=30,
        )

        self.assertTrue(result)
        datetime_mock.now.assert_called_once_with(alert_monitor.db_manager.BR_TZ)

    @patch('alert_monitor.datetime')
    def test_expired_cooldown_does_not_skip_rule(self, datetime_mock):
        now = datetime(2026, 12, 11, 14, 19, 52, tzinfo=timezone.utc)
        datetime_mock.now.return_value = now

        result = alert_monitor._is_in_cooldown(
            now - timedelta(minutes=31),
            cooldown_minutes=30,
        )

        self.assertFalse(result)
        datetime_mock.now.assert_called_once_with(alert_monitor.db_manager.BR_TZ)


class EmailTimeoutTests(unittest.TestCase):
    @patch('alert_monitor.requests.post')
    def test_email_request_uses_bounded_timeout(self, post):
        post.return_value.status_code = 200

        with patch.multiple(
            alert_monitor,
            EMAILJS_SERVICE_ID='service',
            EMAILJS_TEMPLATE_ID='template',
            EMAILJS_PUBLIC_KEY='public',
        ):
            result = alert_monitor.send_email_via_emailjs(
                'recipient@example.com',
                'Alert',
                'Message',
            )

        self.assertTrue(result)
        self.assertEqual(post.call_args.kwargs['timeout'], (5, 15))


if __name__ == '__main__':
    unittest.main()
