
# AEGIS – Dataset Generation Plan

## 1. Purpose

This document describes how synthetic test data will be generated for AEGIS experiments.

## 2. Dataset Generation

Python will generate synthetic records for:

- AI agents
- Permissions
- Operations
- Revocation events
- External service responses
- Test scenarios

## 3. Data Requirements

1. Use unique IDs for all records.
2. Use consistent UTC timestamps.
3. Maintain valid relationships between agents, permissions and operations.
4. Include active and revoked permissions.
5. Include normal and failure scenarios.
6. Include uncertain external outcomes.
7. Never use real personal or payment information.

## 4. Scenario Distribution

The generated dataset should cover:

- Normal execution
- Permission denial
- Permission revocation
- Delayed workers
- Network timeouts
- Duplicate retries
- Backend crashes
- External service failures
- Conflicting evidence
- Compensation attempts

## 5. Data Validation

Before experiments:

1. Check required columns.
2. Check unique identifiers.
3. Validate foreign-key relationships.
4. Validate operation states.
5. Validate timestamp formats.
6. Check for missing values.
7. Check for inconsistent records.

## 6. Reproducibility

Use a fixed random seed when generating randomized data.

Store dataset versions and generation settings.

## 7. Research Integrity

Generated records are synthetic test data.

They must not be described as real-world observations.

Experimental results must be calculated from actual test execution.
