
import json
import os

from core.hashing import calculate_file_hash
from database.db_manager import record_scan


IGNORED_FILES = {
    "baseline.json",
    "security_report.txt"
}


def verify_integrity():
    baseline_path = "baseline.json"
    report_path = "security_report.txt"

    if not os.path.exists(baseline_path):
        raise FileNotFoundError(
            "Baseline not found. Create a baseline first."
        )

    with open(baseline_path, "r") as file:
        baseline = json.load(file)

    current_files = {}
    results = []

    for file_name in os.listdir("."):
        file_path = os.path.join(".", file_name)

        if os.path.isfile(file_path) and file_name not in IGNORED_FILES:
            current_hash = calculate_file_hash(file_path)

            if current_hash is not None:
                current_files[file_name] = current_hash

    for file_name, original_hash in baseline.items():

        if file_name not in current_files:
            result = f"MISSING: {file_name}"

        elif current_files[file_name] != original_hash:
            result = f"MODIFIED: {file_name}"

        else:
            result = f"SAFE: {file_name}"

        results.append(result)

    for file_name in current_files:

        if file_name not in baseline:
            results.append(f"NEW FILE: {file_name}")

    print("\n--- File Integrity Report ---")

    for result in results:
        print(result)

    with open(report_path, "w") as file:
        file.write("\n".join(results))

    print("\nReport saved successfully!")

    # Save scan results in SQLite database
    record_scan(results)

    return results
