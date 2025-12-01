# core/tests.py
from django.test import TransactionTestCase
from django.urls import reverse

class SignalBehaviorTests(TransactionTestCase):
    reset_sequences = True  # optional, makes primary keys deterministic if you want

    def test_sync_signal_and_on_commit_behavior(self):
        # call create-sync
        resp = self.client.get(reverse('create_sync'))
        data = resp.json()
        # elapsed seconds must be >= 2 (allow small margin)
        self.assertGreaterEqual(data['elapsed_seconds'], 1.8)
        # child_count should be 2 (sync + on_commit)
        self.assertEqual(data['child_count'], 2)

    def test_rollback_behavior(self):
        resp = self.client.get(reverse('create_rollback'))
        data = resp.json()
        self.assertIn('Forcing rollback', data['exception'])
        self.assertFalse(data['child_exists_after_rollback'])

    def test_oncommit_endpoint(self):
        resp = self.client.get(reverse('create_oncommit'))
        data = resp.json()
        self.assertTrue(data['exists_after_commit'])
        self.assertFalse(data['exists_after_rollback'])
