
from uuid import uuid4

from external_simulator.simulator import (
    initialize_simulator,
    execute_external_action,
    get_external_transaction
)


def test_external_simulator():

    initialize_simulator()

    operation_id = str(uuid4())

    # Generate fresh keys for every test run
    run_id = uuid4().hex

    commit_key = f"KEY_COMMIT_{run_id}"
    fail_key = f"KEY_FAIL_{run_id}"
    timeout_key = f"KEY_TIMEOUT_{run_id}"
    lost_key = f"KEY_LOST_{run_id}"

    print("\n===== AEGIS EXTERNAL SIMULATOR TEST =====")

    # TEST 1: COMMIT
    print("\nTEST 1: COMMIT")

    result1 = execute_external_action(
        operation_id=operation_id,
        idempotency_key=commit_key,
        action="PAYMENT",
        scenario="COMMIT"
    )

    print(result1)
    assert result1["external_response"] == "COMMITTED"

    # TEST 2: FAIL
    print("\nTEST 2: FAIL")

    result2 = execute_external_action(
        operation_id=operation_id,
        idempotency_key=fail_key,
        action="PAYMENT",
        scenario="FAIL"
    )

    print(result2)
    assert result2["external_response"] == "FAILED"

    # TEST 3: TIMEOUT
    print("\nTEST 3: TIMEOUT")

    result3 = execute_external_action(
        operation_id=operation_id,
        idempotency_key=timeout_key,
        action="PAYMENT",
        scenario="TIMEOUT"
    )

    print(result3)
    assert result3["external_response"] == "TIMEOUT"

    # TEST 4: RESPONSE LOST
    print("\nTEST 4: RESPONSE LOST")

    result4 = execute_external_action(
        operation_id=operation_id,
        idempotency_key=lost_key,
        action="PAYMENT",
        scenario="RESPONSE_LOST"
    )

    print(result4)
    assert result4["external_response"] == "UNKNOWN"

    actual_transaction = get_external_transaction(lost_key)

    assert actual_transaction is not None
    assert actual_transaction["status"] == "COMMITTED"

    print("\nExternal database confirms COMMITTED.")

    # TEST 5: DUPLICATE REQUEST
    print("\nTEST 5: DUPLICATE REQUEST")

    duplicate_result = execute_external_action(
        operation_id=operation_id,
        idempotency_key=commit_key,
        action="PAYMENT",
        scenario="COMMIT"
    )

    print(duplicate_result)

    assert duplicate_result["duplicate"] is True

    print("\nALL EXTERNAL SIMULATOR TESTS PASSED!")


if __name__ == "__main__":
    test_external_simulator()
