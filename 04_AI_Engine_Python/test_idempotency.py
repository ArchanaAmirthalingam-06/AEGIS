
from uuid import uuid4

from external_simulator.simulator import (
    execute_external_action,
    get_transaction_by_operation
)


# ==========================================
# TEST DUPLICATE EXTERNAL REQUEST
# ==========================================

def test_duplicate_external_request():

    operation_id = str(uuid4())

    idempotency_key = f"IDEMPOTENCY_{operation_id}"

    # First external request
    first_response = execute_external_action(
        operation_id=operation_id,
        idempotency_key=idempotency_key,
        action="TEST_PAYMENT",
        scenario="COMMIT"
    )

    print("\nFIRST REQUEST:")
    print(first_response)

    assert first_response["duplicate"] is False

    assert first_response["external_response"] == "COMMITTED"

    first_transaction_id = first_response["transaction_id"]

    # Second request using the SAME idempotency key
    second_response = execute_external_action(
        operation_id=operation_id,
        idempotency_key=idempotency_key,
        action="TEST_PAYMENT",
        scenario="COMMIT"
    )

    print("\nSECOND REQUEST:")
    print(second_response)

    assert second_response["duplicate"] is True

    second_transaction_id = second_response["transaction"]["transaction_id"]

    # Both requests must refer to the same transaction
    assert first_transaction_id == second_transaction_id

    # Verify only one transaction exists for this operation
    transaction = get_transaction_by_operation(
        operation_id
    )

    assert transaction is not None

    assert transaction["transaction_id"] == first_transaction_id

    print("\nIDEMPOTENCY TEST PASSED!")
    print("Duplicate external transaction was prevented.")
