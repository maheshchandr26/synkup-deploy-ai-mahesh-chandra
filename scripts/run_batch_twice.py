
from src.batch import run_batch


def main():
    print("\n========== FIRST BATCH RUN ==========")

    first = run_batch()

    print(first)

    print("\n========== SECOND BATCH RUN ==========")

    second = run_batch()

    print(second)

    # Both runs must represent the same unique documents
    # and the same extracted role count.
    assert first["document_count"] == second["document_count"]

    assert first["job_role_count"] == second["job_role_count"]

    assert (
        first["document_count"]
        == first["processed_count"] + first["skipped_count"]
    )

    assert second["processed_count"] == 0

    assert (
        second["document_count"]
        == second["skipped_count"]
    )

    print("\nSUCCESS")
    print("Both batch runs contain the same document count.")
    print("Both batch runs contain the same extracted role count.")
    print("The second run did not process previously processed PDFs.")


if __name__ == "__main__":
    main()
