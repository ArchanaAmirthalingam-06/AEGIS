# AEGIS – Patent Analysis 01

## Patent Information

- Patent Number: US 12,732,509 B1
- Title: Systems and Methods for Delegated Authority Management, Runtime Enforcement, and Revocation in Autonomous Computational Entities
- Inventor: Marc Berger
- Assignee: Rain Holdings Inc.
- Priority Date: 23 January 2026
- Publication Date: 8 September 2026
- Research Source: https://patents.google.com/patent/US12732509B1/en

## 1. Main Idea

This patent describes a system that manages execution authority for autonomous computational entities.

It uses authority objects to define what an AI agent can do and under which conditions it can execute actions.

## 2. Important Features

1. Authority object creation.
2. Runtime action interception.
3. Dynamic permission modification.
4. Permission revocation.
5. Delegation across multiple agents.
6. Distributed revocation propagation.
7. Partial permission revocation.
8. Execution suppression.
9. Audit and accountability records.
10. Rollback or remediation of effects.

## 3. Important Claim

Independent Claim 1 describes:

- Receiving a delegation request.
- Generating an authority object.
- Associating it with a computational entity.
- Intercepting a proposed action.
- Evaluating the action against authority constraints.
- Controlling execution based on the evaluation.

## 4. Similarities with AEGIS

The following AEGIS features overlap with the disclosed patent concepts:

- Runtime authorization.
- Permission revocation.
- Distributed enforcement.
- Agent delegation.
- Action interception.
- Audit records.
- Execution control.

These features cannot independently establish AEGIS novelty.

## 5. Further Investigation for AEGIS

Investigate the technical mechanisms for:

- Tracking already-started asynchronous operations.
- Identifying the external system's actual commit point.
- Distinguishing committed, failed and uncertain outcomes.
- Handling delayed acknowledgements and network failures.
- Preventing duplicate effects during retries.
- Recording evidence connecting authorization, revocation and external outcomes.
- Handling irreversible operations honestly.

## 6. Preliminary Assessment

This patent presents substantial overlap with the original AEGIS architecture.

The narrower operation-lifecycle and outcome-verification direction requires further comparison against the full claims and other prior art.

No confirmed novelty or patentability conclusion has been reached.

## 7. Source

https://patents.google.com/patent/US12732509B1/en

Research status: First patent reviewed at a preliminary level.