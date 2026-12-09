# AEGIS – Distributed Systems Foundations

## 1. Purpose

This document records the distributed systems concepts needed to design and evaluate AEGIS.

## 2. Saga Pattern

A Saga is a sequence of local transactions across multiple services.

Each successful step may have a corresponding compensating action.

Example:

1. Create an order.
2. Reserve inventory.
3. Process payment.
4. Confirm the order.

If payment fails, the system may release the reserved inventory.

Important limitation:

Compensation is not the same as erasing history. Some external actions cannot be reversed.

Reference:
https://learn.microsoft.com/azure/architecture/reference-architectures/saga/saga

## 3. Transactional Outbox Pattern

The transactional outbox pattern stores a business update and its outgoing event in the same database transaction.

A separate worker publishes the event to a message broker.

Important benefits:

- Reduces inconsistent database and message updates.
- Supports reliable event publication.
- Helps recover after publishing failures.

Important limitation:

Messages may be delivered more than once. Consumers must handle duplicates safely.

Reference:
https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html

## 4. Idempotency

An operation is idempotent when repeating the same operation does not create additional unintended effects.

Example:

A payment request with the same idempotency key should not charge the customer twice, provided the payment service correctly supports that key.

AEGIS investigation:

- Generate a unique operation identifier.
- Track request status.
- Prevent duplicate execution where supported.
- Reconcile the result with the external service.

Important limitation:

Idempotency depends on the external system's implementation. AEGIS cannot assume every API supports it.

## 5. Unknown External Outcomes

Consider this example:

1. An AI agent sends a payment request.
2. The payment provider processes the payment.
3. The response is lost because of a network failure.
4. AEGIS receives a timeout.

The timeout does not prove that payment failed.

AEGIS should classify this as UNKNOWN until it obtains reliable evidence.

Possible reconciliation methods:

- Query the provider using a transaction identifier.
- Check an authoritative transaction status endpoint.
- Process a trusted webhook.
- Compare external records with local operation records.

## 6. Proposed Operation States

Initial state-machine proposal:

- CREATED
- AUTHORIZED
- EXECUTING
- REVOCATION_REQUESTED
- BLOCKED
- COMMITTED
- FAILED
- UNKNOWN
- RECONCILIATION_PENDING
- COMPENSATION_PENDING
- COMPENSATED
- COMPENSATION_FAILED

These states are a starting design. Their transitions must be defined and tested.

## 7. AEGIS Research Hypothesis

A lifecycle-aware reconciliation mechanism may improve the accuracy of external operation outcome classification after permission revocation.

This must be compared against simpler baseline systems.

## 8. Research References

1. Saga Pattern – Microsoft Azure Architecture Center:
https://learn.microsoft.com/azure/architecture/reference-architectures/saga/saga

2. Transactional Outbox – AWS Prescriptive Guidance:
https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html

3. Saga Pattern in Reactive Microservices:
https://www.scitepress.org/Papers/2019/79187/79187.pdf

4. Exactly-once processing and acknowledgment – Google Cloud:
https://docs.cloud.google.com/spanner/docs/queues/queues-at-most-once

## 9. Research Integrity

These patterns are established distributed systems concepts. AEGIS will use them as technical foundations, not claim them as original inventions.

The proposed combination and any additional mechanism must be evaluated against existing research and patent claims.

## 10. Status

Status: Initial technical foundations documented.

Next phase: Define the AEGIS operation lifecycle and its state transitions.