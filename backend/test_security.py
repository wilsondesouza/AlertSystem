import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(__file__))

import db_manager

with patch.dict(os.environ, {'CORS_ALLOWED_ORIGINS': 'http://localhost:5173'}):
    with patch.object(db_manager, 'init_alert_tables'):
        from app import app


class CorsOriginTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_allows_configured_origin(self):
        response = self.client.options(
            '/api/alert-rules',
            headers={
                'Origin': 'http://localhost:5173',
                'Access-Control-Request-Method': 'POST',
            },
        )

        self.assertEqual(
            response.headers.get('Access-Control-Allow-Origin'),
            'http://localhost:5173',
        )

    def test_rejects_unconfigured_origin(self):
        response = self.client.options(
            '/api/alert-rules',
            headers={
                'Origin': 'https://attacker.example',
                'Access-Control-Request-Method': 'POST',
            },
        )

        self.assertNotIn('Access-Control-Allow-Origin', response.headers)


if __name__ == '__main__':
    unittest.main()
