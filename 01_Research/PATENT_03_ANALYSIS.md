# AEGIS – Patent 03 Analysis

## 1. Patent Information

- Patent Number: US 12,670,274 B1
- Title: Dynamically Securing Operations in Agentic Artificial Intelligence Models
- Original Assignee: CyberArk Software Ltd.
- Application Number: US 19/421,537
- Filing Date: December 16, 2025
- Grant Date: June 30, 2026
- Number of Claims: 23

## 2. Main Purpose

This patent describes security mechanisms for controlling operations performed by autonomous AI agents.

It focuses on identifying the purpose and context of an operation and granting only the minimum permissions required.

## 3. Main Technical Features

1. Context-aware operation authorization.
2. Least-privilege permission selection.
3. Ephemeral authorization artifacts.
4. Temporary credentials.
5. Human approval workflows.
6. Runtime operation interception.
7. Policy-based enforcement.
8. Operation monitoring and audit records.
9. Revocation of temporary authorization.
10. Execution-plan validation.

## 4. Important Independent Claim

Claim 1 describes:

- Receiving an operation request from an autonomous component.
- Deriving the purpose or context of the operation.
- Identifying the least-privileged permissions required.
- Issuing an authorization artifact containing temporary permissions.
- Enabling the operation using those permissions.

The patent also describes runtime enforcement and additional operation-validation approaches.

## 5. Similarities with AEGIS

The following concepts overlap with AEGIS:

- Agent authorization.
- Temporary permissions.
- Revocation conditions.
- Runtime enforcement.
- Human approval.
- Audit records.

AEGIS cannot claim these general mechanisms as independently novel.

## 6. AEGIS Research Questions

Investigate whether the patent addresses:

1. Revocation while an external operation is already in progress.
2. Propagation of revocation to distributed workers and retry queues.
3. Detection of stale authorization in delayed operations.
4. Reliable classification of committed, failed and unknown external outcomes.
5. Evidence linking revocation to the final external effect.
6. Recovery after an operation commits but its acknowledgment is lost.

These are comparison questions, not confirmed research gaps.

## 7. Preliminary Comparison

| Feature | CyberArk patent | AEGIS investigation |
|---|---|---|
| Least-privilege authorization | Explicitly addressed | Existing concept |
| Temporary authorization | Explicitly addressed | Existing concept |
| Revocation conditions | Described | Study exact scope |
| Runtime enforcement | Explicitly addressed | Existing concept |
| Audit records | Described | Study evidence requirements |
| Distributed revocation consistency | Requires detailed review | Research candidate |
| Unknown external outcome | Requires detailed review | Research candidate |
| External commit verification | Requires detailed review | Research candidate |
| Recovery after lost acknowledgment | Requires detailed review | Research candidate |

## 8. Preliminary Conclusion

This CyberArk patent is highly relevant to AEGIS because it covers context-aware authorization, ephemeral permissions, runtime enforcement and revocation.

AEGIS should not simply reproduce these security controls.

Further research should investigate the lifecycle of already-started distributed operations and the reliable verification of their external outcomes after revocation.

No confirmed novelty, patentability or freedom to operate has been established.

## 9. Source

Google Patents:
https://patents.google.com/patent/US12670274B1/en

## 10. Review Status

Status: Initial patent analysis completed.

Next action: Examine the complete claims and description, including the patent's runtime enforcement and revocation mechanisms.