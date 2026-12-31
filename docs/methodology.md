# Methodology and trust boundaries

## Assessment objective

A retrospective should identify systemic issues, not repeat the same isolated findings. The engine groups findings by control and root cause, measures exercise recurrence, and flags open actions past due without claiming that any real attack occurred.

## Input contract

Each observation contains exercise ID, observation ID, control label, root-cause category, severity and an action with owner, due time, claimed state and verification reference.

See the exact worked example in `data/synthetic.json`. Object fields are explicit; unknown fields, invalid enumerations, duplicate IDs and malformed values are rejected. The CLI accepts at most 2 MB of local JSON. The output is deterministic and has no external data dependencies.

## Evaluation and revalidation

Unique exercise and observation identifiers prevent duplicate counting. Recurrence is the count of distinct exercises for each control/root-cause pair. Priority is a deterministic ordinal score based on worst observed severity, recurrence and overdue actions. A closed action needs verification evidence; a claimed closed action with no proof stays open.

1. Review the fictional input and run the CLI.
2. Compare the output to the committed example.
3. Change one synthetic control or evidence state and rerun the documented tests.
4. Review remaining gaps with an authorized human owner; record independent verification evidence where applicable.

## Trust boundaries and limitations

- Inputs are local, synthetic data; no network connections, shell commands, deployment or live tests.
- The analysis checks modeled assertions and cannot establish whether a real approval, control, evidence file or remediation is valid.
- IDs are intentionally fictional labels, not sensitive personal data.
- The generated sample is illustrative, not a claim about a real employer or engagement.
- The CLI prints results to stdout; do not enter real credentials or client evidence.
