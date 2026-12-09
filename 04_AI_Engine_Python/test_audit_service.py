
import pytest

from audit.audit_service import (
    record_audit_event,
    get_audit_event,
    get_audit_events
)


def test_audit_event_creation_and_retrieval():

    result = record_audit_event(
        event_type="TEST_AUDIT_EVENT",
        action="TEST_AUDIT_ACTION",
        outcome="SUCCESS",
        resource_type="TEST_RESOURCE",
        resource_id="TEST_RESOURCE_001",
        severity="INFO",
        details={"message": "Audit test successful"}
    )

    assert result is not None

    audit_id = (
        result["audit_id"]
        if isinstance(result, dict)
        else result
    )

    event = get_audit_event(audit_id)

    assert event is not None
    assert event["event_type"] == "TEST_AUDIT_EVENT"
    assert event["action"] == "TEST_AUDIT_ACTION"
    assert event["outcome"] == "SUCCESS"
    assert event["severity"] == "INFO"
    assert event["details"]["message"] == "Audit test successful"


def test_audit_event_filtering():

    record_audit_event(
        event_type="FILTER_TEST_EVENT",
        action="FILTER_TEST_ACTION",
        outcome="SUCCESS",
        resource_type="TEST_RESOURCE",
        resource_id="FILTER_RESOURCE_001",
        severity="INFO",
        details={"test": True}
    )

    events = get_audit_events(
        event_type="FILTER_TEST_EVENT",
        limit=10
    )

    assert len(events) >= 1

    assert all(
        event["event_type"] == "FILTER_TEST_EVENT"
        for event in events
    )


def test_invalid_audit_severity():

    with pytest.raises(ValueError):

        record_audit_event(
            event_type="INVALID_SEVERITY_TEST",
            action="TEST_ACTION",
            outcome="SUCCESS",
            severity="INVALID"
        )


def test_invalid_audit_limit():

    with pytest.raises(ValueError):

        get_audit_events(limit=0)
