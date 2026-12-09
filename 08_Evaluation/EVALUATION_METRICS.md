
# AEGIS – Evaluation Metrics

## 1. Purpose

This document defines the metrics used to evaluate AEGIS.

All metrics will be calculated using experimental observations.

No performance values are claimed before testing.

## 2. Primary Metrics

### A. Revocation Propagation Latency

Measures the time taken for a revocation request to reach and be processed by relevant workers.

Formula:

Propagation Latency = Worker Processing Time - Revocation Request Time

Unit: Milliseconds (ms)

### B. Unauthorized External Effect Rate

Measures the percentage of external effects performed without valid authorization.

Formula:

Unauthorized Effect Rate = (Unauthorized External Effects / Total External Effects) × 100

Lower values are better.

### C. Unknown Outcome Classification Accuracy

Measures whether AEGIS correctly identifies operations whose external outcomes cannot be verified.

Formula:

Unknown Classification Accuracy = (Correct UNKNOWN Classifications / Actual Unknown Cases) × 100

### D. Recovery Correctness

Measures whether the system recovers operation states correctly after failures.

Formula:

Recovery Correctness = (Correctly Recovered Operations / Total Recovery Test Cases) × 100

### E. Duplicate External Effect Rate

Measures how often retries produce duplicate external effects.

Formula:

Duplicate Effect Rate = (Duplicate External Effects / Total External Effects) × 100

### F. Audit Completeness

Measures whether required security and operation events have been recorded.

Formula:

Audit Completeness = (Recorded Required Events / Total Required Events) × 100

### G. Policy Evaluation Latency

Measures the time required to evaluate an authorization decision.

Unit: Milliseconds (ms)

## 3. Supporting Metrics

### A. False Blocking Rate

Measures valid operations incorrectly blocked by the system.

### B. Revocation Event Processing Success

Measures the percentage of revocation events processed successfully.

### C. Reconciliation Time

Measures the time required to resolve an uncertain operation when sufficient external evidence becomes available.

### D. Compensation Success Rate

Measures successful compensation attempts among eligible, authorized compensation attempts.

Compensation success does not mean the original external action never happened.

## 4. Measurement Rules

1. Record timestamps using a consistent clock source.
2. Use unique operation IDs.
3. Keep raw test logs.
4. Repeat experiments under the same conditions.
5. Report averages and suitable percentile values.
6. Record failed and incomplete tests.
7. Separate UNKNOWN outcomes from confirmed failures.
8. Do not hide unsuccessful test cases.

## 5. Result Comparison

Compare these three configurations:

- Baseline A – No Governance
- Baseline B – Static Permission Checking
- Proposed AEGIS – Revocation and Reconciliation

Use the same scenarios and workload for each configuration.

## 6. Reporting

For every metric, report:
- Number of test cases
- Measured result
- Average
- Median
- 95th percentile where appropriate
- Failure cases
- Experimental limitations

## 7. Research Integrity

All target values are hypotheses or engineering goals until measured.

Actual experimental results must be reported honestly, including cases where AEGIS performs poorly.
