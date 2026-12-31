import copy
import json
from pathlib import Path
import unittest
from src.analysis import assess
from src.core import InputError

FIXTURE = Path(__file__).resolve().parents[1] / 'data' / 'synthetic.json'


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(FIXTURE.read_text(encoding='utf-8'))

    def test_deterministic(self):
        self.assertEqual(assess(self.data), assess(copy.deepcopy(self.data)))

    def test_unknown_root_field_rejected(self):
        self.data['unexpected'] = True
        with self.assertRaises(InputError):
            assess(self.data)

    def test_wrong_root_type_rejected(self):
        with self.assertRaises(InputError):
            assess([])

    def test_fixture_prioritizes_recurrence(self):
        report = assess(self.data)
        self.assertEqual(report['recurring_groups'], 1)
        self.assertEqual(report['backlog'][0]['control'], 'Alert triage')
        self.assertEqual(report['backlog'][0]['exercise_count'], 2)
        self.assertEqual(report['backlog'][0]['overdue'], 2)

    def test_same_exercise_is_not_recurrence(self):
        self.data['observations'][1]['exercise'] = 'EX-01'
        self.assertEqual(assess(self.data)['recurring_groups'], 0)

    def test_claimed_closed_needs_evidence(self):
        group = assess(self.data)['backlog'][0]
        self.assertEqual(len(group['open_actions']), 2)
        self.data['observations'][1]['action']['verification_ref'] = 'RETEST-02'
        self.assertEqual(len(assess(self.data)['backlog'][0]['open_actions']), 1)

    def test_duplicate_observation_rejected(self):
        self.data['observations'].append(copy.deepcopy(self.data['observations'][0]))
        with self.assertRaises(InputError):
            assess(self.data)

    def test_invalid_cause_rejected(self):
        self.data['observations'][0]['cause'] = 'invented'
        with self.assertRaises(InputError):
            assess(self.data)
