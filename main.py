
import tkinter as tk
from tkinter import filedialog, messagebox

from core.baseline import create_baseline
from core.integrity_checker import verify_integrity
from database.db_manager import initialize_database


def create_gui():

    root = tk.Tk()

    root.title("Secure File Integrity Monitoring System")
    root.geometry("750x720")
    root.resizable(False, False)

    selected_folder = {"path": None}

    # Initialize database
    try:
        initialize_database()
    except Exception as error:
        messagebox.showerror(
            "Database Error",
            str(error)
        )

    heading = tk.Label(
        root,
        text="Secure File Integrity Monitoring System",
        font=("Arial", 17, "bold")
    )
    heading.pack(pady=20)

    description = tk.Label(
        root,
        text="Monitor file changes using SHA-256 hashing",
        font=("Arial", 11)
    )
    description.pack(pady=5)

    folder_label = tk.Label(
        root,
        text="Selected Folder: None",
        font=("Arial", 10),
        wraplength=680
    )
    folder_label.pack(pady=10)

    status_label = tk.Label(
        root,
        text="Status: Ready",
        font=("Arial", 11),
        fg="blue"
    )
    status_label.pack(pady=8)

    summary_label = tk.Label(
        root,
        text="Scan Summary: Not scanned yet",
        font=("Arial", 11, "bold")
    )
    summary_label.pack(pady=8)

    results_heading = tk.Label(
        root,
        text="Security Scan Results",
        font=("Arial", 12, "bold")
    )
    results_heading.pack(pady=5)

    results_box = tk.Text(
        root,
        height=15,
        width=82,
        font=("Consolas", 10)
    )
    results_box.pack(pady=10)

    # Select Folder
    def select_folder_action():

        folder_path = filedialog.askdirectory(
            title="Select Folder to Monitor"
        )

        if folder_path:

            selected_folder["path"] = folder_path

            folder_label.config(
                text=f"Selected Folder: {folder_path}"
            )

            status_label.config(
                text="Status: Folder Selected",
                fg="blue"
            )

            summary_label.config(
                text="Scan Summary: Ready for baseline"
            )

            results_box.delete("1.0", tk.END)

            results_box.insert(
                tk.END,
                "Folder selected successfully.\n"
                "Create a baseline to begin monitoring."
            )

    select_folder_button = tk.Button(
        root,
        text="Select Folder",
        command=select_folder_action,
        width=30,
        height=2
    )
    select_folder_button.pack(pady=7)

    # Create Baseline
    def baseline_action():

        folder_path = selected_folder["path"]

        if not folder_path:
            messagebox.showwarning(
                "Folder Required",
                "Please select a folder first."
            )
            return

        try:
            baseline = create_baseline(folder_path)

            status_label.config(
                text="Status: Baseline Created Successfully",
                fg="green"
            )

            summary_label.config(
                text=f"Baseline Ready: {len(baseline)} files recorded"
            )

            results_box.delete("1.0", tk.END)

            results_box.insert(
                tk.END,
                "Baseline created successfully.\n"
                f"Total files recorded: {len(baseline)}\n\n"
                "You can now verify your files."
            )

        except Exception as error:

            messagebox.showerror(
                "Baseline Error",
                str(error)
            )

            status_label.config(
                text="Status: Baseline Creation Failed",
                fg="red"
            )

    baseline_button = tk.Button(
        root,
        text="Create Baseline",
        command=baseline_action,
        width=30,
        height=2
    )
    baseline_button.pack(pady=7)

    # Verify Integrity
    def verify_action():

        folder_path = selected_folder["path"]

        if not folder_path:
            messagebox.showwarning(
                "Folder Required",
                "Please select a folder first."
            )
            return

        try:
            results = verify_integrity(folder_path)

            safe_count = sum(
                result.startswith("SAFE:")
                for result in results
            )

            modified_count = sum(
                result.startswith("MODIFIED:")
                for result in results
            )

            missing_count = sum(
                result.startswith("MISSING:")
                for result in results
            )

            new_count = sum(
                result.startswith("NEW FILE:")
                for result in results
            )

            results_box.delete("1.0", tk.END)

            for result in results:
                results_box.insert(
                    tk.END,
                    result + "\n"
                )

            status_label.config(
                text="Status: Scan Completed",
                fg="green"
            )

            summary_label.config(
                text=(
                    f"Safe: {safe_count} | "
                    f"Modified: {modified_count} | "
                    f"Missing: {missing_count} | "
                    f"New: {new_count}"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Verification Error",
                str(error)
            )

            status_label.config(
                text="Status: Verification Failed",
                fg="red"
            )

    verify_button = tk.Button(
        root,
        text="Verify File Integrity",
        command=verify_action,
        width=30,
        height=2
    )
    verify_button.pack(pady=7)

    # Exit
    exit_button = tk.Button(
        root,
        text="Exit",
        command=root.destroy,
        width=30,
        height=2
    )
    exit_button.pack(pady=7)

    root.mainloop()


if __name__ == "__main__":
    create_gui()
