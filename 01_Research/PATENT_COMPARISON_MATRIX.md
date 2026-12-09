# AEGIS – Patent Comparison Matrix

## 1. Purpose

This document compares five initial patent candidates with the proposed AEGIS research direction.

The goal is to identify overlapping technical mechanisms and areas requiring deeper investigation.

This is a preliminary technical comparison, not a legal opinion.

## 2. Patent Comparison

| Patent | Main technical focus | Important overlap with AEGIS |
|---|---|---|
| US 12,732,509 B1 | Delegated authority and runtime enforcement | Authority constraints, action interception, execution control |
| US 12,743,537 B1 | Continuous authorization and execution control | Revocable permission states, mid-execution control, distributed enforcement |
| US 12,670,274 B1 | Dynamic security for agentic AI | Least privilege, temporary permissions, context-based authorization |
| US 12,688,261 B1 | Autonomous agent tool authorization | Delegation artifacts, transaction constraints, side-effect limits |
| US 12,671,588 B1 | Identity-bound authorization and connector mediation | Revocation propagation, delayed consumers, idempotency, linked evidence |

## 3. Claim-Level Observations

### Patent 1 – US 12,732,509 B1

- Claim 1 covers delegated execution authority.
- It includes an authority object with constraints.
- It covers runtime interception before execution.
- It includes allowing, modifying, delaying, attenuating, redirecting and suppressing actions.

**AEGIS implication:** Generic delegated authority and runtime action interception are not suitable as the main claimed contribution.

### Patent 2 – US 12,743,537 B1

- Claim 1 covers continuous and revocable execution authority.
- Claim 2 describes non-binary execution controls.
- Claims 12–13 explicitly address distributed execution environments and synchronized enforcement.
- Claims 14–15 address audit and reconstruction of decisions.

**AEGIS implication:** Distributed enforcement and synchronized permission states already appear in this patent's claims. AEGIS must investigate a more specific technical problem.

### Patent 3 – US 12,670,274 B1

- Claim 1 covers deriving operation purpose or context.
- It identifies least-privileged permissions.
- It issues an authorization artifact with ephemeral permissions.

**AEGIS implication:** Context-aware and temporary authorization are existing concepts.

### Patent 4 – US 12,688,261 B1

- Claim 1 covers authorization of autonomous-agent tool invocation.
- It evaluates fidelity and integrity signals.
- It uses machine-verifiable delegation artifacts.
- The description discusses transaction and side-effect limits.

**AEGIS implication:** Tool authorization and delegation-token mechanisms are existing concepts.

### Patent 5 – US 12,671,588 B1

- Claim 1 covers identity-bound authorization and connector mediation.
- It uses request digests and capability tokens.
- It includes connector execution and evidence lineage.
- The description discusses revocation, delayed consumers, idempotency and verification.

**AEGIS implication:** Revocation propagation, delayed-consumer handling and evidence lineage cannot be assumed to be unexplored.

## 4. Cross-Patent Overlap

| Technical concept | Preliminary prior-art observation |
|---|---|
| Agent authorization | Strong overlap |
| Delegated permissions | Strong overlap |
| Runtime interception | Strong overlap |
| Continuous authorization | Strong overlap |
| Revocation | Strong overlap |
| Distributed enforcement | Explicitly present in Patent 2 |
| Delayed consumer handling | Discussed in Patent 5 |
| Idempotency and replay protection | Present in Patent 4 and Patent 5 |
| Audit and evidence lineage | Present in multiple patents |
| External commit reconciliation | Requires deeper investigation |
| Lost external acknowledgment handling | Requires deeper investigation |
| Accurate unknown-outcome classification | Requires deeper investigation |
| Compensation correctness | Requires deeper investigation |

## 5. Revised AEGIS Research Direction

Investigate the following focused problem:

**How can a system reconcile the actual external state of an already-started operation with its authorization and revocation history when an external API response is delayed, lost or ambiguous?**

Candidate technical components:

1. Operation lifecycle state machine.
2. External transaction correlation identifiers.
3. Idempotent retry handling.
4. Authoritative outcome verification.
5. Unknown-outcome classification.
6. Reconciliation after service crashes.
7. Compensation tracking where supported.
8. Evidence linking authorization, revocation and external outcomes.

These are candidate mechanisms for research and experimentation. They are not established as novel.

## 6. Research Hypothesis

A lifecycle-aware reconciliation mechanism may improve the accuracy of external operation outcome classification after permission revocation compared with a basic authorization gateway.

This hypothesis must be tested experimentally.

## 7. Important Limitations

- An already committed irreversible operation cannot always be cancelled.
- An API timeout does not prove that an operation failed.
- A local database record alone cannot prove that an external system committed.
- Compensation does not always restore the exact original state.
- AEGIS must distinguish confirmed, failed and unknown outcomes.

## 8. Next Research Tasks

1. Search for academic papers on distributed transaction recovery.
2. Study the Saga pattern and compensating transactions.
3. Study idempotency and exactly-once processing limitations.
4. Study transactional outbox and inbox patterns.
5. Search for research on external API reconciliation after lost acknowledgments.
6. Compare relevant patents in India, the United States and international patent databases.
7. Obtain a professional patent review before making legal conclusions.

## 9. Preliminary Conclusion

The five patents show substantial prior art around agent authorization, revocation, runtime enforcement, distributed control and evidence generation.

The proposed external-state reconciliation problem is a candidate research direction that needs further literature and patent review.

No confirmed novelty, patentability or freedom to operate has been established.

## 10. Review Status

Status: Preliminary five-patent comparison completed.

Next phase: Academic literature review and technical foundations of distributed transaction recovery.