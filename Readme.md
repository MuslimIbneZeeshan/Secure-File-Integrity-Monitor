
# Secure File Integrity Monitoring System

## Project Overview
This project is a Python-based file integrity monitoring system.
It uses the SHA-256 hashing algorithm to detect changes in files.

## Features
- Generate SHA-256 file hashes
- Create a trusted file baseline
- Detect modified files
- Detect missing files
- Detect newly added files
- Generate a security report
- Simple graphical user interface using Tkinter

## Technologies Used
- Python
- Tkinter
- hashlib
- JSON

## How to Run
1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   python main.py

## Security Algorithm
The system calculates SHA-256 hashes of files and compares
them with the hashes stored in the baseline.

If a file's hash changes, the system reports it as modified.
