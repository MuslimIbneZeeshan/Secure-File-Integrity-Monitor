
import os

APP_DATA_DIR = os.path.join(
    os.environ["LOCALAPPDATA"],
    "SecureFileMonitor"
)

os.makedirs(APP_DATA_DIR, exist_ok=True)

BASELINE_PATH = os.path.join(
    APP_DATA_DIR,
    "baseline.json"
)

DATABASE_PATH = os.path.join(
    APP_DATA_DIR,
    "security.db"
)

REPORT_PATH = os.path.join(
    APP_DATA_DIR,
    "security_report.txt"
)

