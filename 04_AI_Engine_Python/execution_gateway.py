
from operation_registry import get_operation

from permission_registry import get_permission

from external_simulator.simulator import (
    execute_external_action
)

from audit.audit_service import record_audit_event


# ==========================================
# AEGIS EXECUTION SECURITY GATEWAY
# ==========================================

def execute_authorized_external_action(
    operation_id: str,
    idempotency_key: str,
    action: str,
    scenario: str
):

    # Step 1: Get operation
    operation = get_operation(operation_id)

    if operation is None:

        record_audit_event(
            event_type="EXECUTION_DENIED",
            action="GET_OPERATION",
            outcome="BLOCKED",
            resource_type="OPERATION",
            resource_id=operation_id,
            severity="WARNING",
            details={
                "reason": "Operation not found"
            }
        )

        raise PermissionError(
            "Operation not found. External execution blocked."
        )

    # Step 2: Get current permission state
    permission = get_permission(
        operation["permission_id"]
    )

    if permission is None:

        record_audit_event(
            event_type="EXECUTION_DENIED",
            action="CHECK_PERMISSION",
            outcome="BLOCKED",
            resource_type="PERMISSION",
            resource_id=operation["permission_id"],
            severity="WARNING",
            details={
                "operation_id": operation_id,
                "reason": "Permission not found"
            }
        )

        raise PermissionError(
            "Permission not found. External execution blocked."
        )

    # Step 3: Verify current permission
    if permission["status"] != "ACTIVE":

        record_audit_event(
            event_type="EXECUTION_DENIED",
            action="VERIFY_PERMISSION",
            outcome="BLOCKED",
            resource_type="PERMISSION",
            resource_id=operation["permission_id"],
            severity="WARNING",
            details={
                "operation_id": operation_id,
                "permission_status": permission["status"],
                "reason": "Permission is not ACTIVE"
            }
        )

        raise PermissionError(
            "Permission revoked. External execution blocked."
        )

    # Step 4: Check revocation flag
    if operation["revocation_detected"]:

        record_audit_event(
            event_type="REVOCATION_DETECTED",
            action="CHECK_REVOCATION",
            outcome="BLOCKED",
            resource_type="OPERATION",
            resource_id=operation_id,
            severity="CRITICAL",
            details={
                "permission_id": operation["permission_id"],
                "reason": "Revocation detected before execution"
            }
        )

        raise PermissionError(
            "Revocation detected. External execution blocked."
        )

    # Step 5: Check operation status
    allowed_statuses = [
        "CREATED",
        "EXECUTING"
    ]

    if operation["status"] not in allowed_statuses:

        record_audit_event(
            event_type="EXECUTION_DENIED",
            action="CHECK_OPERATION_STATUS",
            outcome="BLOCKED",
            resource_type="OPERATION",
            resource_id=operation_id,
            severity="WARNING",
            details={
                "operation_status": operation["status"],
                "reason": "Operation status is not allowed"
            }
        )

        raise PermissionError(
            "Operation is not authorized for execution."
        )

    # Step 6: Record execution start
    record_audit_event(
        event_type="EXTERNAL_ACTION_STARTED",
        action="EXECUTE_EXTERNAL_ACTION",
        outcome="STARTED",
        resource_type="OPERATION",
        resource_id=operation_id,
        severity="INFO",
        details={
            "permission_id": operation["permission_id"],
            "action": action,
            "scenario": scenario,
            "idempotency_key": idempotency_key
        }
    )

    # Step 7: Execute external action
    try:

        result = execute_external_action(
            operation_id=operation_id,
            idempotency_key=idempotency_key,
            action=action,
            scenario=scenario
        )

    except Exception as error:

        record_audit_event(
            event_type="EXTERNAL_ACTION_FAILED",
            action="EXECUTE_EXTERNAL_ACTION",
            outcome="ERROR",
            resource_type="OPERATION",
            resource_id=operation_id,
            severity="ERROR",
            details={
                "error": str(error),
                "action": action,
                "scenario": scenario
            }
        )

        raise

    # Step 8: Record actual external execution outcome

    if result.get("duplicate") is True:

        previous_transaction = result.get(
            "transaction",
            {}
        )

        record_audit_event(
            event_type="EXTERNAL_ACTION_DUPLICATE",
            action="EXECUTE_EXTERNAL_ACTION",
            outcome="DUPLICATE",
            resource_type="OPERATION",
            resource_id=operation_id,
            severity="WARNING",
            details={
                "action": action,
                "scenario": scenario,
                "previous_transaction": previous_transaction
            }
        )

    else:

        external_response = result.get(
            "external_response",
            "UNKNOWN"
        )

        if external_response == "COMMITTED":

            event_type = "EXTERNAL_ACTION_COMPLETED"
            severity = "INFO"

        elif external_response == "FAILED":

            event_type = "EXTERNAL_ACTION_FAILED"
            severity = "ERROR"

        else:

            event_type = "EXTERNAL_ACTION_OUTCOME_UNKNOWN"
            severity = "WARNING"

        record_audit_event(
            event_type=event_type,
            action="EXECUTE_EXTERNAL_ACTION",
            outcome=external_response,
            resource_type="OPERATION",
            resource_id=operation_id,
            severity=severity,
            details={
                "action": action,
                "scenario": scenario,
                "external_result": result
            }
        )

    return result
