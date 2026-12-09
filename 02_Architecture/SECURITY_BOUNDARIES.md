
# AEGIS – Security Boundaries

## 1. Purpose

This document defines the security responsibilities and boundaries of AEGIS components.

The main goal is to prevent AI agents from performing unauthorized external actions.

## 2. Core Security Principle

AI agents can suggest and request actions.

However, AI agents cannot independently approve or execute sensitive external operations.

The Java backend and deterministic policy engine control authorization.

## 3. Component Responsibilities

### A. Human User
- Creates tasks.
- Grants permissions.
- Reviews approval requests.
- Revokes permissions.

### B. Python AI Engine
- Understands user instructions.
- Plans operations.
- Coordinates agents.
- Sends operation requests.

It cannot:
- Grant itself permissions.
- Override a revocation.
- Bypass the execution gateway.

### C. Java Backend
- Authenticates requests.
- Checks current permission status.
- Manages revocation.
- Tracks operation lifecycle.
- Controls access to execution services.

### D. OPA Policy Engine
- Evaluates security policies.
- Returns ALLOW or DENY decisions.
- Applies deterministic policy rules.

It cannot independently perform external operations.

### E. Execution Gateway
- Receives authorized operation requests.
- Performs final authorization checks.
- Blocks unauthorized requests.
- Sends approved requests to external services.
- Records execution evidence.

### F. Async Workers
- Process queued operations.
- Recheck current authorization before new external effects.
- Reject stale or revoked authorization.
- Record execution results.

### G. Reconciliation Worker
- Checks external operation status.
- Collects authoritative evidence when available.
- Classifies outcomes as COMMITTED, FAILED or UNKNOWN.
- Never assumes a timeout means failure.

## 4. Trust Boundaries

### Boundary 1 – User to Platform
User requests must be authenticated.

### Boundary 2 – AI Engine to Java Backend
AI-generated requests are untrusted until validated.

### Boundary 3 – Java Backend to Policy Engine
Authorization decisions must follow deterministic policies.

### Boundary 4 – Execution Gateway to External Services
Only approved operations can pass through this gateway.

### Boundary 5 – External Services to AEGIS
External responses must be validated and associated with the correct operation.

## 5. Revocation Rules

1. Revoked permissions must not authorize new external effects.
2. Delayed workers must check current permission state.
3. Revocation must propagate to relevant queued operations.
4. Already committed operations cannot be assumed cancelled.
5. Uncertain external outcomes must remain UNKNOWN until sufficient evidence is available.

## 6. Failure Handling

- If authorization state is unavailable, high-risk operations must fail closed.
- If policy evaluation fails, high-risk operations must not proceed.
- If external status cannot be verified, record UNKNOWN.
- If a worker crashes, recovery must use operation records and idempotency safeguards.
- Compensation requires separate authorization.

## 7. Security Evidence

AEGIS should record:
- Who requested the operation.
- Which agent initiated it.
- Which permission was used.
- When authorization was checked.
- When revocation was requested.
- Which policy decision was made.
- What the external service reported.
- How the final operation status was determined.

## 8. Research Focus

The research will evaluate whether these security boundaries can reduce unauthorized external effects after permission revocation, especially in asynchronous and distributed workflows.
