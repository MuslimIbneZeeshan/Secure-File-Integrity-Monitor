
import json
import os

from core.hashing import calculate_file_hash
from core.paths import BASELINE_PATH

IGNORED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "venv",
    ".venv"
}


def create_baseline(folder_path):
    """Create a recursive SHA-256 baseline."""

    folder_path = os.path.abspath(folder_path)

    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path.")

    baseline = {}

    for root, directories, files in os.walk(folder_path):

        directories[:] = [
            directory for directory in directories
            if directory not in IGNORED_DIRECTORIES
        ]

        for file_name in files:

            file_path = os.path.abspath(
                os.path.join(root, file_name)
            )

            if file_path == os.path.abspath(BASELINE_PATH):
                continue

            relative_path = os.path.relpath(
                file_path,
                folder_path
            )

            file_hash = calculate_file_hash(file_path)

            if file_hash is not None:
                baseline[relative_path] = file_hash

    baseline_data = {
        "folder_path": folder_path,
        "files": baseline
    }

    with open(BASELINE_PATH, "w") as file:
        json.dump(baseline_data, file, indent=4)

    print("Baseline created successfully!")
    print(f"Total files recorded: {len(baseline)}")
    print(f"Baseline location: {BASELINE_PATH}")

    return baseline
