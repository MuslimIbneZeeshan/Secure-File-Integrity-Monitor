
import json
import os

from core.hashing import calculate_file_hash
from core.paths import BASELINE_PATH, REPORT_PATH, DATABASE_PATH
from database.db_manager import record_scan


IGNORED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "venv",
    ".venv"
}

IGNORED_FILES = {
    os.path.abspath(BASELINE_PATH),
    os.path.abspath(REPORT_PATH),
    os.path.abspath(DATABASE_PATH)
}


def verify_integrity(folder_path):
    """Verify files recursively against the saved baseline."""

    folder_path = os.path.abspath(folder_path)

    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path.")

    if not os.path.exists(BASELINE_PATH):
        raise FileNotFoundError(
            "Baseline not found. Create a baseline first."
        )

    with open(BASELINE_PATH, "r") as file:
        baseline_data = json.load(file)

    baseline_folder = baseline_data.get("folder_path")

    if baseline_folder != folder_path:
        raise ValueError(
            "Selected folder does not match the baseline folder. "
            "Create a new baseline for this folder."
        )

    baseline = baseline_data.get("files", {})

    current_files = {}
    results = []

    for root, directories, files in os.walk(folder_path):

        directories[:] = [
            directory for directory in directories
            if directory not in IGNORED_DIRECTORIES
        ]

        for file_name in files:

            file_path = os.path.abspath(
                os.path.join(root, file_name)
            )

            if file_path in IGNORED_FILES:
                continue

            relative_path = os.path.relpath(
                file_path,
                folder_path
            )

            current_hash = calculate_file_hash(file_path)

            if current_hash is not None:
                current_files[relative_path] = current_hash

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

    with open(REPORT_PATH, "w") as file:
        file.write("\n".join(results))

    print(f"\nReport saved at: {REPORT_PATH}")

    record_scan(results)

    return results
