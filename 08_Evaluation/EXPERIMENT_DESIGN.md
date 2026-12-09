
# AEGIS – Experiment Design

## 1. Research Objective

Evaluate whether AEGIS can control and verify external effects of asynchronous AI agent operations after permission revocation.

## 2. Experimental Environment

The initial experiments will use:
- Java Spring Boot backend
- Python AI agent simulator
- PostgreSQL database
- Open Policy Agent
- Message queue
- Mock external API
- Docker-based test environment

All initial tests will use synthetic data and sandbox services.

## 3. Baseline Systems

Three configurations will be compared.

### Baseline A – No Governance
- Agent directly requests external operations.
- No centralized revocation enforcement.
- Operation outcomes are recorded by the simulator.

### Baseline B – Static Permission Checking
- Permission is checked before an operation starts.
- Later worker execution does not necessarily recheck permission.

### Proposed System – AEGIS
- Centralized authorization.
- Revocation event propagation.
- Worker authorization rechecks.
- Operation lifecycle tracking.
- External outcome reconciliation.
- Evidence recording.

## 4. Test Scenarios

### Test 1 – Normal Revocation
Revoke permission before the operation starts.

Expected result:
The operation must be blocked.

### Test 2 – Delayed Worker
Revoke permission while an operation is waiting in a queue.

Expected result:
The worker must reject the operation before creating a new external effect.

### Test 3 – Network Timeout
External service receives a request but the response is lost.

Expected result:
The operation must be classified as UNKNOWN until verified.

### Test 4 – Duplicate Retry
Submit the same operation multiple times after a timeout.

Expected result:
Idempotency safeguards should prevent duplicate effects where supported.

### Test 5 – Backend Crash
Crash the backend during operation processing.

Expected result:
Recovery must identify uncertain operations and reconcile their outcomes.

### Test 6 – Operation Already Committed
Revoke permission after the external service has committed the operation.

Expected result:
AEGIS must preserve COMMITTED status and must not claim the operation was cancelled.

### Test 7 – Child Agent
A parent agent delegates work to a child agent.

Expected result:
Revocation must prevent the child from using revoked authority for new external effects.

### Test 8 – External Service Unavailable
Make the external status API unavailable.

Expected result:
The outcome must remain UNKNOWN if it cannot be verified.

## 5. Evaluation Metrics

### A. Revocation Propagation Latency
Time between the revocation request and relevant worker processing.

### B. Unauthorized External Effects
Number of external effects performed using revoked permissions.

### C. Unknown Outcome Classification
Correctness of UNKNOWN classification when external outcomes cannot be verified.

### D. Recovery Correctness
Whether the system reaches the correct operation state after failures.

### E. Duplicate Effect Rate
Number of duplicate external effects caused by retries.

### F. Audit Completeness
Percentage of required operation and security events recorded with sufficient evidence.

### G. Policy Evaluation Latency
Time required to evaluate an authorization decision.

## 6. Experimental Method

1. Configure each baseline system.
2. Run the same synthetic scenarios.
3. Repeat tests under controlled conditions.
4. Record all operation events.
5. Compare the results.
6. Investigate failures and incorrect classifications.
7. Report averages, distributions and limitations.

## 7. Expected Outcomes

The hypothesis is that AEGIS can improve control and evidence collection for asynchronous operations after permission revocation.

This is a research hypothesis, not an achieved result.

Actual performance must be established through experiments.

## 8. Limitations

- Mock APIs cannot represent every real external service.
- Results depend on network and workload conditions.
- Some external services do not support idempotency or status verification.
- Irreversible committed operations cannot always be cancelled.
- Experimental results must not be presented as production guarantees.
