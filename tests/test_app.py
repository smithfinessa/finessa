import os, tempfile, unittest
class AppSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(); os.environ['DATABASE_PATH']=cls.tmp.name+'/test.db'
        from db import init_db
        from seed import seed
        init_db(); seed()
        from app import app
        app.config.update(TESTING=True, SECRET_KEY='test')
        cls.client=app.test_client()
    @classmethod
    def tearDownClass(cls): cls.tmp.cleanup()
    def test_health(self):
        r=self.client.get('/health'); self.assertEqual(r.status_code,200); self.assertEqual(r.json['status'],'ok')
    def test_home(self): self.assertEqual(self.client.get('/').status_code,200)
    def test_presenter_asset(self):
        r=self.client.get('/static/img/finessa-presenter.webp')
        self.assertEqual(r.status_code,200)
        self.assertEqual(r.mimetype,'image/webp')
        r.close()
    def test_plans(self): self.assertEqual(len(self.client.get('/api/plans').json['plans']),4)
    def test_jurisdiction(self): self.assertEqual(self.client.get('/api/jurisdiction/resolve?jurisdiction=MI').json['jurisdiction_code'],'MI')
    def test_provider_status(self): self.assertEqual(self.client.get('/api/legal/providers').status_code,200)

    def test_text_assistant_flow(self):
        import re

        with self.client.application.test_client() as client:
            page = client.get('/assistant')
            self.assertEqual(page.status_code, 200)
            token = re.search(r'id="assistantPageCsrf" value="([^"]+)"', page.get_data(as_text=True))
            self.assertIsNotNone(token)
            response = client.post(
                '/api/finessa/chat',
                json={'message': 'Help me organize discovery records'},
                headers={'X-CSRF-Token': token.group(1)},
            )
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json['mode'], 'legal-information')
            self.assertTrue(response.json['answer'])
            self.assertIn('/cases', [action['href'] for action in response.json['actions']])

    def test_workspace_denies_unauthenticated_access_when_configured(self):
        from unittest.mock import patch

        with self.client.application.test_client() as client, patch('app.ACCESS_PASSWORD', 'fixture-password'):
            response = client.get('/cases')
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location, '/login?next=/cases')
