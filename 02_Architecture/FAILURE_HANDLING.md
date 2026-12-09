
# AEGIS – Failure Handling

## 1. Purpose

This document defines how AEGIS handles failures during asynchronous and distributed AI agent operations.

The goal is to avoid unauthorized actions and incorrect operation status.

## 2. Failure Scenarios

### Scenario 1 – Network Timeout

Problem:
An external service receives a request, but AEGIS does not receive the response.

Expected handling:
- Do not assume the operation failed.
- Mark the operation as UNKNOWN.
- Start reconciliation.
- Check external transaction status if supported.

### Scenario 2 – Permission Revoked During Execution

Problem:
A user revokes permission while an operation is executing.

Expected handling:
- Record the revocation time.
- Notify relevant workers.
- Block new external effects that depend on the revoked permission.
- Check whether the existing operation committed.
- Preserve the operation outcome as COMMITTED, FAILED or UNKNOWN.

### Scenario 3 – Delayed Worker

Problem:
A queued operation is processed after its permission was revoked.

Expected handling:
- Worker checks current authorization.
- Reject the operation if permission is revoked.
- Record the denial.
- Do not trust an old authorization result.

### Scenario 4 – Duplicate Retry

Problem:
A network failure causes the same operation to be submitted again.

Expected handling:
- Use a stable idempotency key where supported.
- Check whether the previous request already committed.
- Avoid creating duplicate external effects.
- Record retry attempts.

### Scenario 5 – Backend Crash

Problem:
The Java backend crashes during operation processing.

Expected handling:
- Recover operation records after restart.
- Identify operations without confirmed outcomes.
- Start reconciliation.
- Preserve existing audit evidence.

### Scenario 6 – External Service Unavailable

Problem:
The external service cannot be contacted.

Expected handling:
- Do not assume success or failure.
- Keep the operation UNKNOWN when its outcome is uncertain.
- Retry status checks using controlled backoff.
- Avoid unsafe duplicate execution.

### Scenario 7 – Conflicting External Evidence

Problem:
Different responses or status checks provide conflicting results.

Expected handling:
- Do not arbitrarily select a result.
- Preserve all evidence.
- Mark the outcome as UNKNOWN or requiring manual review.
- Resolve using authoritative external records where available.

## 3. Failure Handling Principles

1. Fail closed for high-risk authorization uncertainty.
2. Never treat a timeout as proof of failure.
3. Use idempotency where supported.
4. Keep operation history.
5. Preserve external evidence.
6. Reconcile uncertain operations.
7. Do not claim an irreversible action was cancelled.
8. Track compensation separately.

## 4. Recovery Process

1. Detect the failure.
2. Record the failure event.
3. Identify affected operations.
4. Check current permission status.
5. Query external operation status when possible.
6. Update the operation state using verified evidence.
7. Record the recovery decision.
8. Escalate unresolved outcomes for manual review.

## 5. Research Evaluation

AEGIS will be tested using:
- Network delays
- Lost acknowledgments
- Worker crashes
- Duplicate requests
- Permission revocation
- External service failures
- Conflicting status responses

Measurements will include:
- Recovery correctness
- Unauthorized external effects
- Unknown outcome classification
- Revocation propagation delay
- Duplicate operation rate
- Audit evidence completeness

## 6. Limitations

AEGIS cannot guarantee cancellation of an operation that has already committed externally.

Some external services may not provide transaction-status APIs or idempotency support.

In those situations, the system must preserve uncertainty rather than invent a confirmed outcome.
