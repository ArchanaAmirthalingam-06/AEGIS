
import csv
from pathlib import Path

DATASET_DIR = Path(__file__).parent

CSV_FILES = [
    "agents.csv",
    "permissions.csv",
    "operations.csv",
    "revocations.csv",
    "external_events.csv",
    "test_cases.csv",
]


def validate_csv(filename):
    file_path = DATASET_DIR / filename

    if not file_path.exists():
        print(f"❌ MISSING: {filename}")
        return False

    try:
        with file_path.open(
            "r", encoding="utf-8-sig", newline=""
        ) as file:

            # Remove empty lines before reading CSV
            lines = [line for line in file if line.strip()]

            if not lines:
                print(f"❌ EMPTY FILE: {filename}")
                return False

            reader = csv.DictReader(lines)
            rows = list(reader)

            if not reader.fieldnames:
                print(f"❌ EMPTY HEADER: {filename}")
                return False

            if any(not column.strip() for column in reader.fieldnames):
                print(f"❌ INVALID HEADER: {filename}")
                return False

            print(f"✅ VALID: {filename}")
            print(f"   Rows: {len(rows)}")
            print(f"   Columns: {len(reader.fieldnames)}")

        return True

    except (OSError, csv.Error, UnicodeError) as error:
        print(f"❌ ERROR: {filename} - {error}")
        return False


def main():
    print("=" * 45)
    print("       AEGIS DATASET VALIDATION")
    print("=" * 45)

    passed = 0

    for filename in CSV_FILES:
        if validate_csv(filename):
            passed += 1

    print("\n" + "=" * 45)
    print(f"VALID FILES: {passed}/{len(CSV_FILES)}")
    print("=" * 45)

    if passed == len(CSV_FILES):
        print("All CSV files passed basic validation!")
    else:
        print("Please check the invalid files.")


if __name__ == "__main__":
    main()
