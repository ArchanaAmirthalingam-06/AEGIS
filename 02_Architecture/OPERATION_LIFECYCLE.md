# AEGIS – Operation Lifecycle Design

## 1. Purpose

The operation lifecycle defines how AEGIS tracks an AI-agent operation from initial authorization to its final external outcome.

## 2. Operation Lifecycle States

### CREATED

The agent has submitted an operation request.

No external action has been performed.

### AUTHORIZED

AEGIS has checked the applicable policy and granted permission.

### EXECUTING

The operation has been sent to an execution gateway or external service.

### REVOCATION_REQUESTED

The user has requested permission revocation.

AEGIS records the revocation event and initiates enforcement and reconciliation.

### BLOCKED

The operation was prevented before the relevant external effect occurred.

This state requires evidence that the operation was not executed.

### COMMITTED

The external system has authoritatively confirmed that the operation completed.

### FAILED

Reliable evidence confirms that the external operation failed without committing the intended effect.

### UNKNOWN

The system cannot yet determine whether the external operation committed or failed.

A timeout alone must not be classified as FAILED.

### RECONCILIATION_PENDING

AEGIS is waiting for reliable external evidence to resolve an uncertain outcome.

### COMPENSATION_PENDING

An operation committed, and a supported compensating action has been requested.

### COMPENSATED

The external system confirms that the compensating action completed.

### COMPENSATION_FAILED

The compensating action failed or could not be completed.

## 3. Example Scenario

1. User authorizes a payment.
2. AEGIS creates an operation identifier.
3. The agent sends the request through the execution gateway.
4. Payment provider receives the request.
5. User revokes permission.
6. AEGIS records the revocation.
7. AEGIS checks the provider's transaction status.
8. The provider confirms whether the payment committed, failed or remains uncertain.
9. AEGIS records the evidence.

## 4. Important Security Rules

1. New external effects must not be authorized using revoked permissions.
2. Revocation must be propagated to relevant workers.
3. An operation already committed cannot be assumed to be cancelled.
4. Network timeouts must produce UNKNOWN when the outcome is uncertain.
5. Duplicate retries must use safe idempotency mechanisms where supported.
6. Compensation must be separately authorized and tracked.
7. Every important state transition must have an audit record.

## 5. Initial State Transition Rules

| Current state | Event | Possible next state |
|---|---|---|
| CREATED | Permission approved | AUTHORIZED |
| CREATED | Permission denied | BLOCKED |
| AUTHORIZED | Execution starts | EXECUTING |
| AUTHORIZED | Permission revoked before execution | BLOCKED |
| EXECUTING | Revocation received | REVOCATION_REQUESTED |
| REVOCATION_REQUESTED | External success confirmed | COMMITTED |
| REVOCATION_REQUESTED | External failure confirmed | FAILED |
| REVOCATION_REQUESTED | Outcome cannot be verified | UNKNOWN |
| UNKNOWN | Verification begins | RECONCILIATION_PENDING |
| RECONCILIATION_PENDING | External success confirmed | COMMITTED |
| RECONCILIATION_PENDING | External failure confirmed | FAILED |
| COMMITTED | Compensation requested | COMPENSATION_PENDING |
| COMPENSATION_PENDING | Compensation confirmed | COMPENSATED |
| COMPENSATION_PENDING | Compensation unsuccessful | COMPENSATION_FAILED |

These are initial design transitions. Implementation must account for concurrency, late messages and conflicting evidence.

## 6. Important Design Principle

AEGIS must distinguish between:

- Authorization state.
- Execution state.
- External transaction state.
- Compensation state.

They are related, but they are not interchangeable.

## 7. Status

Status: Initial operation lifecycle designed.

Next phase: Define the AEGIS system architecture and module interactions.