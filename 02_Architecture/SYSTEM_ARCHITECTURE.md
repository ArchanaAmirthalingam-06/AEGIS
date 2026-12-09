
# AEGIS – System Architecture

## 1. Architecture Overview

AEGIS is a security and governance platform that controls AI agent operations.

It monitors agent requests, checks permissions, handles revocation, tracks external operations, and records evidence.

## 2. Main Components

### A. User Interface
- Web Dashboard
- Mobile Application
- Public API

Users can monitor agents, approve actions, and revoke permissions.

### B. Java Backend – Spring Boot
The Java backend is the main control system.

Responsibilities:
- User authentication
- Agent registration
- Authorization management
- Permission revocation
- Operation tracking
- API management

### C. Python AI Engine
The Python engine manages AI agents.

Responsibilities:
- Understand user requests
- Plan tasks
- Coordinate multiple agents
- Request external operations

Important: The AI model cannot make final security decisions.

### D. OPA Policy Engine
Open Policy Agent (OPA) checks security policies.

It helps decide whether an operation is allowed or denied.

### E. Execution Gateway
The execution gateway is the controlled path to external services.

Before an external operation:
1. Receive the agent's request.
2. Check current authorization.
3. Evaluate the security policy.
4. Allow or block the operation.
5. Record the decision.

### F. Operation Registry
Stores operation details and lifecycle states.

Examples:
- CREATED
- AUTHORIZED
- EXECUTING
- COMMITTED
- FAILED
- UNKNOWN

### G. Database – PostgreSQL
Stores:
- Users
- Agents
- Permissions
- Revocation records
- Operation records
- Audit evidence

### H. Queue and Workers
Handles asynchronous operations and delayed tasks.

Workers must check current authorization before performing new external effects.

### I. Reconciliation Worker
Checks uncertain external operation outcomes.

Possible results:
- COMMITTED
- FAILED
- UNKNOWN

A timeout alone does not prove that an operation failed.

## 3. System Architecture Diagram

```mermaid
flowchart TD
    U[Human User]
    UI[Web / Mobile / Public API]
    JAVA[Java Spring Boot Backend]
    AUTH[Authorization and Revocation Service]
    REG[Operation Registry]
    OPA[OPA Policy Engine]
    GATE[Execution Gateway]
    PY[Python AI Engine]
    AGENT[AI Agents]
    QUEUE[Queue and Async Workers]
    EXT[External Sandbox APIs]
    REC[Reconciliation Worker]
    DB[(PostgreSQL Database)]
    AUDIT[Audit Evidence]

    U --> UI
    UI --> JAVA
    JAVA --> AUTH
    JAVA --> REG
    PY --> AGENT
    AGENT --> JAVA
    AUTH --> OPA
    OPA --> GATE
    GATE --> EXT
    GATE --> QUEUE
    QUEUE --> AUTH
    QUEUE --> EXT
    EXT --> REC
    REC --> REG
    AUTH --> DB
    REG --> DB
    REC --> DB
    JAVA --> AUDIT
    GATE --> AUDIT
    REC --> AUDIT
```

## 4. Main Operation Flow

1. User gives a task to an AI agent.
2. Python AI engine prepares an operation request.
3. Java backend receives the request.
4. Authorization service checks permission.
5. OPA evaluates the security policy.
6. Execution gateway allows or blocks the operation.
7. If allowed, the external operation is started.
8. AEGIS tracks its execution status.
9. If permission is revoked, relevant workers receive the revocation.
10. Reconciliation checks uncertain outcomes.
11. AEGIS records the final known status and evidence.

## 5. Important Security Rules

- AI agents cannot bypass the execution gateway.
- LLM output is never the final security authority.
- Revoked permissions cannot authorize new external effects.
- Workers must not rely only on old permission decisions.
- A timeout must not automatically be treated as failure.
- Already committed external operations cannot be assumed cancelled.
- Compensation requires separate authorization.
- Important state changes must be recorded as audit evidence.

## 6. Research Focus

AEGIS focuses on tracking and controlling already-started asynchronous and distributed operations after permission revocation.

The research will investigate:
- Revocation propagation
- Delayed worker authorization
- External transaction outcome verification
- Unknown outcome reconciliation
- Retry and idempotency handling
- Crash recovery
- Verifiable audit evidence

## 7. System Limitations

- External services may not support operation cancellation.
- Some services may not provide reliable transaction-status APIs.
- AEGIS cannot guarantee reversal of irreversible committed operations.
- If an outcome cannot be verified, the operation must remain UNKNOWN.
- Full distributed atomicity across independent external services is not assumed.
