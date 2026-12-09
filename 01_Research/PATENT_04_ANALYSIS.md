# AEGIS – Patent 04 Analysis

## 1. Patent Information

- Patent Number: US 12,688,261 B1
- Title: Methods and Systems for Authorizing Invocation of a Tool by an Autonomous Artificial Intelligence Agent
- Assignee: Daon Technology
- Inventors: Raphael A. Rodriguez and Thomas Grissen
- Application Number: US 19/552,620
- Filing Date: February 27, 2026
- Grant Date: July 21, 2026
- Number of Claims: 20

## 2. Main Purpose

This patent describes a method for authorizing tool invocation by autonomous AI agents.

It evaluates whether the agent is behaving consistently with its associated person and whether its execution behaviour is within an expected range.

## 3. Main Technical Features

1. AI-agent tool invocation authorization.
2. Agent-to-person behavioural fidelity evaluation.
3. Agent execution integrity evaluation.
4. Context-aware policy checkpoints.
5. Machine-verifiable delegation artifacts.
6. Least-privilege authorization constraints.
7. Bounded validity intervals.
8. Rate and concurrency limits.
9. Transaction and side-effect constraints.
10. Cryptographic binding to execution context.
11. Nonces and replay protection.
12. Runtime attestation evidence.

## 4. Important Independent Claim

Claim 1 describes:

- Receiving a tool invocation request from an autonomous AI agent.
- Obtaining a fidelity signal.
- Obtaining an integrity signal.
- Evaluating policy rules using these signals and request context.
- Generating a machine-verifiable delegation artifact.
- Encoding permitted actions, scope and a bounded validity interval.
- Effecting the tool invocation based on the delegation artifact.

## 5. Similarities with AEGIS

The following concepts overlap with AEGIS:

- Agent tool authorization.
- Policy checkpoints.
- Delegated authority.
- Least-privilege permissions.
- Transaction and side-effect constraints.
- Cryptographic authorization evidence.
- Replay protection.

These concepts must not be claimed as independently novel in AEGIS.

## 6. AEGIS Research Questions

Investigate whether the patent addresses:

1. Revocation after a tool invocation has already started.
2. Revocation propagation to delayed distributed workers.
3. Handling of queued operations after authorization expires or is revoked.
4. Determining whether an external transaction committed.
5. Identifying an unknown outcome after a lost API response.
6. Recovering operation state after a service crash.
7. Linking authorization evidence to independently verified external effects.

These are investigation questions, not confirmed research gaps.

## 7. Preliminary Comparison

| Feature | Daon patent | AEGIS investigation |
|---|---|---|
| Tool invocation authorization | Explicitly addressed | Existing concept |
| Fidelity and integrity checks | Explicitly addressed | Existing concept |
| Delegation artifacts | Explicitly addressed | Existing concept |
| Least-privilege constraints | Explicitly addressed | Existing concept |
| Transaction constraints | Included | Study exact scope |
| Revocation after execution begins | Requires detailed review | Research candidate |
| Distributed delayed-worker handling | Requires detailed review | Research candidate |
| External commit verification | Requires detailed review | Research candidate |
| Unknown outcome detection | Requires detailed review | Research candidate |

## 8. Preliminary Conclusion

This patent covers detailed mechanisms for authorizing autonomous AI-agent tool invocations.

AEGIS must avoid simply implementing another delegation-token or tool-authorization system.

Further investigation should focus on the operation lifecycle after revocation and the reliable determination of external outcomes.

No confirmed research gap, novelty, patentability or freedom to operate has been established.

## 9. Sources

Google Patents:
https://patents.google.com/patent/US12688261B1/en

USPTO Patent Gazette:
https://patentsgazette.uspto.gov/week29/OG/html/1548-3/US12688261-20260721.html

## 10. Review Status

Status: Initial patent analysis completed.

Next action: Compare the full claims and description with the AEGIS operation lifecycle and distributed revocation architecture.