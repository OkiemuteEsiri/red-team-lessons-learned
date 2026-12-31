"""Turns fictional exercise retrospectives into a prioritized backlog of recurring control failures and overdue actions."""
from .core import InputError, choice, require_object, rows, text, timestamp, unique

WEIGHT = {'low': 1, 'medium': 2, 'high': 3, 'critical': 4}
CAUSES = {'process', 'configuration', 'visibility', 'ownership', 'training'}


def assess(data):
    require_object(data, {'as_of', 'observations'}, 'retrospective')
    now = timestamp(data['as_of'], 'as_of')
    seen, groups = set(), {}
    for item in rows(data['observations'], 'observations'):
        require_object(item, {'id', 'exercise', 'control', 'cause', 'severity', 'action'}, 'observation')
        oid = unique(item['id'], seen, 'observation ID')
        exercise = text(item['exercise'], 'exercise')
        control = text(item['control'], 'control')
        cause = choice(item['cause'], CAUSES, 'cause')
        severity = choice(item['severity'], set(WEIGHT), 'severity')
        action = require_object(item['action'], {'owner', 'due_at', 'state', 'verification_ref'}, 'action')
        owner = text(action['owner'], 'owner')
        due = timestamp(action['due_at'], 'due')
        state = choice(action['state'], {'open', 'claimed_closed'}, 'action state')
        proof = action['verification_ref']
        if proof is not None:
            text(proof, 'verification reference')
        if state == 'open' and proof is not None:
            raise InputError('open action cannot carry closure evidence')
        verified = state == 'claimed_closed' and proof is not None
        group = groups.setdefault((control, cause), {'exercises': set(), 'severity': 0, 'open_actions': [], 'overdue': 0})
        group['exercises'].add(exercise)
        group['severity'] = max(group['severity'], WEIGHT[severity])
        if not verified:
            overdue = now > due
            group['open_actions'].append({'observation_id': oid, 'owner': owner, 'overdue': overdue})
            group['overdue'] += overdue
    results = []
    for (control, cause), group in groups.items():
        recurrence = len(group['exercises'])
        priority = 10 * group['severity'] + 4 * (recurrence - 1) + 3 * group['overdue']
        results.append({'control': control, 'cause': cause, 'exercise_count': recurrence,
                        'recurring': recurrence > 1, 'priority': priority, 'overdue': group['overdue'],
                        'open_actions': sorted(group['open_actions'], key=lambda a: a['observation_id'])})
    results.sort(key=lambda r: (-r['priority'], r['control'], r['cause']))
    return {'mode': 'synthetic-offline', 'observations': len(seen), 'recurring_groups': sum(x['recurring'] for x in results), 'backlog': results}
