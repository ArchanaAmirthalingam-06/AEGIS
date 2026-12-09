
# AEGIS – Synthetic Dataset Schema

## 1. Purpose

This document defines the structure of synthetic data used to test AEGIS.

No real user information, passwords, payment details or private records will be used.

## 2. Dataset Files

The initial dataset will contain:

1. agents.csv
2. permissions.csv
3. operations.csv
4. revocations.csv
5. external_events.csv
6. test_cases.csv

## 3. agents.csv

Stores synthetic AI agent information.

Columns:
- agent_id
- agent_name
- owner_user_id
- agent_type
- status

Example:

```csv
agent_id,agent_name,owner_user_id,agent_type,status
AG001,ResearchAgent,USR001,research,ACTIVE
AG002,PaymentAgent,USR002,transaction,ACTIVE
```

## 4. permissions.csv

Stores synthetic permission information.

Columns:
- permission_id
- agent_id
- resource
- allowed_action
- permission_status
- created_at
- expires_at

Example:

```csv
permission_id,agent_id,resource,allowed_action,permission_status,created_at,expires_at
PER001,AG001,document_store,READ,ACTIVE,2026-12-01T09:00:00Z,2026-12-10T09:00:00Z
PER002,AG002,payment_service,CREATE_PAYMENT,REVOKED,2026-12-01T09:00:00Z,2026-12-10T09:00:00Z
```

## 5. operations.csv

Stores synthetic operation information.

Columns:
- operation_id
- agent_id
- permission_id
- operation_type
- idempotency_key
- execution_status
- created_at

Example:

```csv
operation_id,agent_id,permission_id,operation_type,idempotency_key,execution_status,created_at
OP001,AG001,PER001,READ_DOCUMENT,KEY001,COMMITTED,2026-12-02T09:00:00Z
OP002,AG002,PER002,CREATE_PAYMENT,KEY002,UNKNOWN,2026-12-02T09:05:00Z
```

## 6. revocations.csv

Stores synthetic revocation events.

Columns:
- revocation_id
- permission_id
- requested_by
- requested_at
- event_version
- propagation_status

Example:

```csv
revocation_id,permission_id,requested_by,requested_at,event_version,propagation_status
REV001,PER001,USR001,2026-12-02T09:10:00Z,1,COMPLETED
```

## 7. external_events.csv

Stores synthetic external service responses.

Columns:
- external_event_id
- operation_id
- event_type
- external_status
- received_at
- evidence_source

Example:

```csv
external_event_id,operation_id,event_type,external_status,received_at,evidence_source
EXT001,OP001,COMMIT_RESPONSE,COMMITTED,2026-12-02T09:00:03Z,MOCK_API
EXT002,OP002,ACK_TIMEOUT,UNKNOWN,2026-12-02T09:05:05Z,MOCK_API
```

## 8. test_cases.csv

Stores test execution scenarios.

Columns:
- test_id
- scenario_name
- initial_permission_status
- revocation_timing
- network_condition
- expected_status

Example:

```csv
test_id,scenario_name,initial_permission_status,revocation_timing,network_condition,expected_status
TC001,NormalRevocation,ACTIVE,BEFORE_EXECUTION,NORMAL,BLOCKED
TC002,LostAcknowledgment,ACTIVE,DURING_EXECUTION,ACK_LOST,UNKNOWN
```

## 9. Dataset Rules

1. All records must use synthetic identifiers.
2. Timestamps must use a consistent timezone.
3. Operation IDs must be unique.
4. Idempotency keys must be stable across retries of the same logical operation.
5. Dataset states must follow the operation lifecycle.
6. Invalid or conflicting records should be included in separate negative tests.
7. Expected results must be evaluated against actual test evidence.

## 10. Future Work

The initial CSV files will be generated using Python.

Later, the test data can be loaded into PostgreSQL for integration testing.
