# Red Team Lessons Learned and Recurrence Analyzer

Turns fictional exercise retrospectives into a prioritized backlog of recurring control failures and overdue actions.

## Problem and scope

A retrospective should identify systemic issues, not repeat the same isolated findings. The engine groups findings by control and root cause, measures exercise recurrence, and flags open actions past due without claiming that any real attack occurred.

## What the project demonstrates

Unique exercise and observation identifiers prevent duplicate counting. Recurrence is the count of distinct exercises for each control/root-cause pair. Priority is a deterministic ordinal score based on worst observed severity, recurrence and overdue actions. A closed action needs verification evidence; a claimed closed action with no proof stays open.

## Architecture

```text
Invented local JSON fixture -> strict schema validation -> assessment logic -> deterministic JSON report
                                  |                           |
                                  +------ unit tests ---------+
```

- `src/analysis.py`: domain-specific assessment.
- `src/core.py`: shared fail-closed validation of strings, identities, structures and timestamps.
- `src/cli.py`: bounded local JSON ingestion and deterministic reporting.
- `data/synthetic.json`: reproducible invented scenario.
- `reports/example-output.json`: actual output generated from the fixture.
- `tests/test_analysis.py`: positive, negative, and boundary tests.
- `docs/methodology.md`: input contract, limitations and revalidation.
- `.github/workflows/ci.yml`: least-privilege checks with pinned action commits.

## Run locally

Requires Python 3.12+, no third-party packages or network access.

```bash
python -m unittest discover -s tests -v
python -m src.cli data/synthetic.json
```

The CLI exits 2 on invalid input. A successful assessment does not imply that every control passes; inspect the JSON result. This is an offline engineering demonstration, not production penetration testing.

## Method and limitations

See [methodology](docs/methodology.md) and the [generated sample report](reports/example-output.json). All evidence is fictional; no employer/customer data or live targets are included. Validation of the input is not validation of the real world. Authorization decisions, real evidence and risk acceptance remain human responsibilities.
