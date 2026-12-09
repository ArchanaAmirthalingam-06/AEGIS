
# AEGIS – Revocation Protocol

## 1. Purpose

This document defines how AEGIS handles permission revocation across AI agents, backend services, queues and asynchronous workers.

The goal is to prevent revoked permissions from authorizing new external effects.

## 2. Revocation Request

When a user revokes an agent's permission:

1. Authenticate the user.
2. Validate the permission and ownership.
3. Record the revocation request.
4. Change the permission status to REVOKED.
5. Record the revocation timestamp.
6. Publish a revocation event for relevant workers.
7. Record propagation and processing results.

## 3. Revocation Event

Each revocation event should contain:

- revocation_id
- permission_id
- agent_id
- requested_by
- requested_at
- event_version
- propagation_status

The event must have a unique identifier so duplicate delivery can be handled safely.

## 4. Worker Behaviour

When a worker receives a revocation event:

1. Identify affected operations.
2. Check their current execution status.
3. Stop or block operations that have not started an external effect.
4. Recheck authorization before any new external effect.
5. Record the worker's decision.
6. Report the processing result.

Workers must not rely only on old permission decisions.

## 5. Operations Already Executing

If an operation has already started:

- Request cancellation if the external service supports it.
- Do not assume cancellation succeeded.
- Query the external operation status when possible.
- Record COMMITTED, FAILED or UNKNOWN based on evidence.
- Consider compensation only through a separately authorized process.

## 6. Revocation Propagation

AEGIS should track:

- Revocation request time
- Event publication time
- Worker receipt time
- Worker processing time
- Final propagation status

This information will help measure revocation propagation latency.

## 7. Concurrency and Duplicate Events

The system must handle:

- Duplicate revocation events
- Delayed revocation events
- Out-of-order messages
- Concurrent operation requests
- Backend restarts
- Workers processing stale messages

Use event identifiers, version checks and idempotent processing where appropriate.

A worker must verify current authorization before performing a new external effect.

## 8. Security Rules

1. Revoked permissions cannot authorize new external effects.
2. Revocation must be recorded before propagation is considered complete.
3. High-risk operations must fail closed when authorization cannot be verified.
4. Revocation does not automatically undo committed external operations.
5. Every revocation decision must have supporting evidence.

## 9. Research Measurements

AEGIS will evaluate:

- Revocation propagation latency
- Unauthorized post-revocation external effects
- Delayed worker behaviour
- Duplicate event handling
- Concurrent request handling
- Recovery after worker failure

## 10. Limitations

Revocation cannot guarantee that every external service immediately stops an operation already in progress.

The actual outcome depends on external service capabilities and the point at which the operation was committed.
