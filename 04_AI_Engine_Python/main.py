
from fastapi import FastAPI, HTTPException, Query, Depends
from pydantic import BaseModel
from datetime import datetime, timezone

from database.database import initialize_database

from security import verify_api_key

from audit.audit_service import (
    initialize_audit_table,
    get_audit_event,
    get_audit_events,
    get_audit_events_count
)

from operation_registry import (
    create_operation,
    get_operation,
    get_all_operations,
    update_operation_status,
    mark_revocation_detected,
    update_external_outcome
)

from permission_registry import (
    register_permission,
    get_permission,
    get_all_permissions,
    revoke_permission_and_update_operations,
    is_permission_active
)


# ==========================================
# AEGIS APPLICATION
# ==========================================

app = FastAPI(
    title="AEGIS API",
    description=(
        "Distributed Revocation and External Effect "
        "Assurance for Autonomous AI Systems"
    ),
    version="1.0.0"
)


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

@app.on_event("startup")
def startup_event():

    initialize_database()

    initialize_audit_table()

    print("AEGIS SQLite database initialized successfully!")
    print("AEGIS Audit Service initialized successfully!")


# ==========================================
# REQUEST MODELS
# ==========================================

class OperationRequest(BaseModel):
    agent_id: str
    permission_id: str


class PermissionRequest(BaseModel):
    permission_id: str


class RevokeRequest(BaseModel):
    reason: str


class StatusUpdateRequest(BaseModel):
    status: str


class ExternalOutcomeRequest(BaseModel):
    outcome: str


# ==========================================
# HOME API
# ==========================================

@app.get("/")
def home():

    return {
        "project": "AEGIS",
        "message": "AEGIS API is running successfully!",
        "status": "ACTIVE"
    }


# ==========================================
# HEALTH API
# ==========================================

@app.get("/health")
def health_check():

    return {
        "status": "HEALTHY",
        "service": "AEGIS Python AI Engine",
        "database": "SQLite",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


# ==========================================
# CREATE PERMISSION
# ==========================================

@app.post("/permissions")
def create_permission(request: PermissionRequest):

    existing = get_permission(request.permission_id)

    if existing is not None:

        raise HTTPException(
            status_code=409,
            detail="Permission already exists"
        )

    return register_permission(request.permission_id)


# ==========================================
# LIST PERMISSIONS
# ==========================================

@app.get("/permissions")
def list_permissions():

    return get_all_permissions()


# ==========================================
# READ SINGLE PERMISSION
# ==========================================

@app.get("/permissions/{permission_id}")
def read_permission(permission_id: str):

    permission = get_permission(permission_id)

    if permission is None:

        raise HTTPException(
            status_code=404,
            detail="Permission not found"
        )

    return permission


# ==========================================
# ATOMIC PERMISSION REVOCATION
# ==========================================

@app.post("/permissions/{permission_id}/revoke")
def revoke_existing_permission(
    permission_id: str,
    request: RevokeRequest
):

    permission, affected_operations = (
        revoke_permission_and_update_operations(
            permission_id,
            request.reason
        )
    )

    if permission is None:

        raise HTTPException(
            status_code=404,
            detail="Permission not found"
        )

    return {
        "permission": permission,
        "affected_operations": affected_operations,
        "affected_count": len(affected_operations)
    }


# ==========================================
# CREATE OPERATION - FAIL-CLOSED SECURITY
# ==========================================

@app.post("/operations")
def register_operation(request: OperationRequest):

    try:

        operation = create_operation(
            request.agent_id,
            request.permission_id
        )

    except ValueError as error:

        raise HTTPException(
            status_code=403,
            detail=str(error)
        )

    return operation


# ==========================================
# LIST OPERATIONS
# ==========================================

@app.get("/operations")
def list_operations():

    return get_all_operations()


# ==========================================
# READ SINGLE OPERATION
# ==========================================

@app.get("/operations/{operation_id}")
def read_operation(operation_id: str):

    operation = get_operation(operation_id)

    if operation is None:

        raise HTTPException(
            status_code=404,
            detail="Operation not found"
        )

    return operation


# ==========================================
# UPDATE OPERATION STATUS
# ==========================================

@app.patch("/operations/{operation_id}/status")
def change_operation_status(
    operation_id: str,
    request: StatusUpdateRequest
):

    try:

        operation = update_operation_status(
            operation_id,
            request.status
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    if operation is None:

        raise HTTPException(
            status_code=404,
            detail="Operation not found"
        )

    return operation


# ==========================================
# MANUAL REVOCATION DETECTION
# ==========================================

@app.post("/operations/{operation_id}/detect-revocation")
def detect_operation_revocation(operation_id: str):

    operation = mark_revocation_detected(operation_id)

    if operation is None:

        raise HTTPException(
            status_code=404,
            detail="Operation not found"
        )

    return operation


# ==========================================
# UPDATE EXTERNAL OUTCOME
# ==========================================

@app.patch("/operations/{operation_id}/external-outcome")
def change_external_outcome(
    operation_id: str,
    request: ExternalOutcomeRequest
):

    try:

        operation = update_external_outcome(
            operation_id,
            request.outcome
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    if operation is None:

        raise HTTPException(
            status_code=404,
            detail="Operation not found"
        )

    return operation


# ==========================================
# AUDIT API - LIST AUDIT EVENTS
# API KEY PROTECTED
# ==========================================

@app.get(
    "/audit/events",
    dependencies=[Depends(verify_api_key)]
)
def list_audit_events(
    event_type: str | None = None,
    resource_id: str | None = None,
    limit: int = Query(default=50, ge=1, le=500),
    offset: int = Query(default=0, ge=0)
):

    try:

        events = get_audit_events(
            event_type=event_type,
            resource_id=resource_id,
            limit=limit,
            offset=offset
        )

        total_count = get_audit_events_count(
            event_type=event_type,
            resource_id=resource_id
        )

        return {
            "count": total_count,
            "returned": len(events),
            "limit": limit,
            "offset": offset,
            "events": events
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==========================================
# AUDIT API - READ SINGLE AUDIT EVENT
# API KEY PROTECTED
# ==========================================

@app.get(
    "/audit/events/{audit_id}",
    dependencies=[Depends(verify_api_key)]
)
def read_audit_event(audit_id: str):

    event = get_audit_event(audit_id)

    if event is None:

        raise HTTPException(
            status_code=404,
            detail="Audit event not found"
        )

    return event
