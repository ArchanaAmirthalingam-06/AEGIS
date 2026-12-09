
# AEGIS – Data Model

## 1. Purpose

This document defines the main data entities required by AEGIS.

The database will use PostgreSQL.

## 2. Main Entities

### A. User
Stores platform user details.

Fields:
- user_id
- name
- email
- created_at

### B. Agent
Stores registered AI agent details.

Fields:
- agent_id
- agent_name
- owner_user_id
- status
- created_at

### C. Permission
Stores permissions assigned to agents.

Fields:
- permission_id
- agent_id
- resource
- allowed_action
- status
- created_at
- expires_at

### D. Revocation
Stores permission revocation requests.

Fields:
- revocation_id
- permission_id
- requested_by
- reason
- requested_at
- propagation_status

### E. Operation
Tracks every requested external operation.

Fields:
- operation_id
- agent_id
- permission_id
- operation_type
- external_reference
- execution_status
- created_at
- updated_at

### F. Operation Event
Records operation lifecycle changes.

Fields:
- event_id
- operation_id
- previous_state
- new_state
- event_type
- event_timestamp

### G. External Evidence
Stores evidence received from external services.

Fields:
- evidence_id
- operation_id
- external_reference
- evidence_type
- evidence_data
- received_at

### H. Compensation
Tracks separately authorized compensation actions.

Fields:
- compensation_id
- operation_id
- authorization_reference
- compensation_status
- created_at
- completed_at

### I. Audit Record
Stores important security decisions and system events.

Fields:
- audit_id
- actor_id
- operation_id
- event_type
- decision
- timestamp
- evidence_hash

## 3. Entity Relationships

- One user can own multiple agents.
- One agent can have multiple permissions.
- One permission can have multiple revocation records over time.
- One agent can request multiple operations.
- One operation can have multiple lifecycle events.
- One operation can have multiple external evidence records.
- One operation can have zero or more compensation attempts.
- Important actions can generate audit records.

## 4. Important Design Rules

1. Every operation must have a unique operation ID.
2. External requests should use idempotency keys when supported.
3. Revocation records must preserve the original request time.
4. Operation events should be append-only.
5. External evidence must retain its source and timestamp.
6. UNKNOWN is a valid operation status.
7. Compensation must have its own authorization record.
8. Do not store passwords or API secrets as plain text.

## 5. Research Considerations

The data model must help investigate:

- Which permission authorized an operation?
- Was that permission revoked?
- When did the revocation occur?
- Did a delayed worker use stale authorization?
- Did the external service commit the operation?
- What evidence supports the final status?
- Was compensation attempted and successful?

## 6. Future Implementation

The initial database schema will be implemented using Java Spring Boot and PostgreSQL.

The schema may change after testing and evaluation.
