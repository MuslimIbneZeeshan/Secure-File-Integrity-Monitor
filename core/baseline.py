
import json
import os

from core.hashing import calculate_file_hash


IGNORED_FILES = {
    "baseline.json",
    "security_report.txt"
}


def create_baseline(folder_path):
    baseline = {}

    if not os.path.isdir(folder_path):
        raise ValueError("Invalid folder path.")

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path) and file_name not in IGNORED_FILES:
            file_hash = calculate_file_hash(file_path)

            if file_hash is not None:
                baseline[file_name] = file_hash

    with open("baseline.json", "w") as file:
        json.dump(baseline, file, indent=4)

    print("Baseline created successfully!")
    print(f"Total files recorded: {len(baseline)}")

    return baseline
