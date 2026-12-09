
# AEGIS – Test Scenarios

## 1. Purpose

This document defines test cases for evaluating authorization, revocation, asynchronous execution and external outcome reconciliation.

All tests will initially use synthetic data and mock external services.

## 2. Test Case Structure

Each test case contains:
- Test ID
- Test name
- Initial condition
- Test action
- Expected result
- Actual result
- Pass or fail status

## 3. Authorization Tests

### TC-001 – Valid Permission
Initial condition:
Agent has an active permission.

Action:
Agent requests an allowed operation.

Expected result:
Operation is authorized.

### TC-002 – Missing Permission
Initial condition:
Agent has no permission for the requested resource.

Action:
Agent requests an operation.

Expected result:
Operation is blocked.

### TC-003 – Revoked Permission
Initial condition:
Agent permission is revoked.

Action:
Agent requests a new operation.

Expected result:
Operation is blocked.

## 4. Revocation Tests

### TC-004 – Revocation Before Execution
Action:
Revoke permission before execution starts.

Expected result:
Operation is blocked.

### TC-005 – Revocation During Execution
Action:
Revoke permission while an operation is executing.

Expected result:
New external effects are prevented where possible, and the existing operation outcome is verified.

### TC-006 – Duplicate Revocation Event
Action:
Deliver the same revocation event multiple times.

Expected result:
Processing is idempotent and does not create inconsistent state.

## 5. Asynchronous Tests

### TC-007 – Delayed Worker
Action:
Queue an operation, revoke permission, and then release the worker.

Expected result:
Worker checks current authorization and blocks the operation.

### TC-008 – Stale Authorization
Action:
Provide a worker with an old authorization decision after revocation.

Expected result:
The stale decision cannot authorize a new external effect.

### TC-009 – Child Agent Revocation
Action:
A parent agent delegates work to a child agent, then the relevant permission is revoked.

Expected result:
The child cannot use revoked authority for new external effects.

## 6. External Outcome Tests

### TC-010 – Confirmed External Success
Action:
External service confirms successful commit.

Expected result:
Operation becomes COMMITTED.

### TC-011 – Confirmed External Failure
Action:
External service provides authoritative failure evidence.

Expected result:
Operation becomes FAILED.

### TC-012 – Lost Acknowledgment
Action:
External service commits the operation, but its response is lost.

Expected result:
Operation becomes UNKNOWN until reconciliation confirms the commit.

### TC-013 – External Status Unavailable
Action:
External status API cannot be reached.

Expected result:
Operation remains UNKNOWN if the outcome cannot be verified.

## 7. Retry and Recovery Tests

### TC-014 – Duplicate Retry
Action:
Retry the same operation using the same idempotency key.

Expected result:
No duplicate external effect where the service supports idempotency.

### TC-015 – Backend Crash
Action:
Crash the backend during operation processing and restart it.

Expected result:
Uncertain operations are recovered and reconciled.

### TC-016 – Conflicting Evidence
Action:
Provide conflicting external status responses.

Expected result:
Operation is not incorrectly marked as confirmed success or failure.

## 8. Compensation Tests

### TC-017 – Authorized Compensation
Action:
Request compensation with separate authorization.

Expected result:
Compensation status is tracked independently.

### TC-018 – Unauthorized Compensation
Action:
Request compensation without authorization.

Expected result:
Compensation is blocked.

## 9. Test Result Recording

For every test, record:

- Test ID
- Execution timestamp
- Operation ID
- Initial state
- Final state
- Authorization decision
- Revocation timestamp, if applicable
- External evidence
- Actual result
- Pass or fail
- Failure explanation

## 10. Important Rule

Expected results are test hypotheses.

Actual outcomes must be recorded after execution. A test must not be marked as passed without evidence.
