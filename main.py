# importing necessary libraries
import hashlib
import os
import json
import tkinter as tk


from core.hashing import calculate_file_hash


def calculate_file_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


print("SHA-256 Hash Generator")







# creating a baseline of file hashes for integrity monitoring


def create_baseline(folder_path):
    baseline = {}

    ignored_files = [
        "baseline.json",
        "security_report.txt"
    ]

    for file_name in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file_name)

        if (
            os.path.isfile(file_path)
            and file_name not in ignored_files
        ):
            file_hash = calculate_file_hash(file_path)
            baseline[file_name] = file_hash

    with open("baseline.json", "w") as file:
        json.dump(baseline, file, indent=4)

    print("Baseline created successfully!")
    print(f"Total files recorded: {len(baseline)}")





# veifying the integrity of files against the baseline


def verify_integrity():
    with open("baseline.json", "r") as file:
        baseline = json.load(file)

    current_files = {}
    results = []

    ignored_files = [
        "baseline.json",
        "security_report.txt"
    ]

    for file_name in os.listdir("."):
        file_path = os.path.join(".", file_name)

        if os.path.isfile(file_path) and file_name not in ignored_files:
            current_hash = calculate_file_hash(file_path)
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

    with open("security_report.txt", "w") as file:
        file.write("\n".join(results))

    print("\nReport saved successfully!")

    return results



#Creating the GUI for the Secure File Integrity Monitoring System

def create_gui():
    root = tk.Tk()

    root.title("Secure File Integrity Monitor")
    root.geometry("700x700")
    root.resizable(False, False)

    heading = tk.Label(
        root,
        text="Secure File Integrity Monitoring System",
        font=("Arial", 16, "bold")
    )
    heading.pack(pady=20)

    description = tk.Label(
        root,
        text="Monitor file changes using SHA-256 hashing",
        font=("Arial", 11)
    )
    description.pack(pady=5)

    status_label = tk.Label(
        root,
        text="Status: Ready",
        font=("Arial", 11),
        fg="blue"
    )
    status_label.pack(pady=10)

    # Scan Summary
    summary_label = tk.Label(
        root,
        text="Scan Summary: Not scanned yet",
        font=("Arial", 11, "bold")
    )
    summary_label.pack(pady=5)

    # Results Heading
    results_heading = tk.Label(
        root,
        text="Security Scan Results",
        font=("Arial", 12, "bold")
    )
    results_heading.pack(pady=5)

    # Results Display
    results_box = tk.Text(
        root,
        height=15,
        width=75,
        font=("Consolas", 10)
    )
    results_box.pack(pady=10)

    # Create Baseline
    def baseline_action():
        create_baseline(".")

        status_label.config(
            text="Status: Baseline Created Successfully",
            fg="green"
        )

        summary_label.config(
            text="Scan Summary: Baseline Ready"
        )

        results_box.delete("1.0", tk.END)
        results_box.insert(
            tk.END,
            "Baseline created successfully.\n"
            "You can now verify your files."
        )

    baseline_button = tk.Button(
        root,
        text="Create Baseline",
        command=baseline_action,
        width=30,
        height=2
    )
    baseline_button.pack(pady=8)

    # Verify Integrity
    def verify_action():
        results = verify_integrity()

        status_label.config(
            text="Status: Scan Completed",
            fg="green"
        )

        results_box.delete("1.0", tk.END)

        safe_count = 0
        modified_count = 0
        missing_count = 0
        new_count = 0

        for result in results:
            results_box.insert(tk.END, result + "\n")

            if result.startswith("SAFE:"):
                safe_count += 1
            elif result.startswith("MODIFIED:"):
                modified_count += 1
            elif result.startswith("MISSING:"):
                missing_count += 1
            elif result.startswith("NEW FILE:"):
                new_count += 1

        summary_label.config(
            text=(
                f"Safe: {safe_count} | "
                f"Modified: {modified_count} | "
                f"Missing: {missing_count} | "
                f"New: {new_count}"
            )
        )

    verify_button = tk.Button(
        root,
        text="Verify File Integrity",
        command=verify_action,
        width=30,
        height=2
    )
    verify_button.pack(pady=8)

    exit_button = tk.Button(
        root,
        text="Exit",
        command=root.destroy,
        width=30,
        height=2
    )
    exit_button.pack(pady=8)

    root.mainloop()




if __name__ == "__main__":
    create_gui()