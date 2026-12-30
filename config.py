"""Settings, category advice and the sample incident library."""
import os
BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "incidents.db")
DATA_PATH = os.path.join(BASE, "data", "incidents.csv")
MODEL_PATH = os.path.join(BASE, "models", "model.joblib")
METRICS_PATH = os.path.join(BASE, "models", "metrics.json")
SECRET_KEY = os.environ.get("SECRET_KEY") or os.urandom(24).hex()
MIN_SCORE = 0.50  # below this the result is "Uncertain"
CATEGORIES = ["Phishing", "Malware", "Unauthorized Access"]
ACTIONS = {
    "Phishing": ["Do not click links or open attachments", "Verify the sender through a known channel",
                 "Reset any password that was entered", "Enable multi-factor authentication"],
    "Malware": ["Isolate the affected system from the network", "Run a full antivirus scan",
                "Keep antivirus and software updated", "Restore from clean backups if files are damaged"],
    "Unauthorized Access": ["Reset compromised credentials and end sessions", "Enable multi-factor authentication",
                            "Review login activity logs", "Review access permissions"],
    "Uncertain": ["Add detail: what happened, how, and to which system", "Ask a security analyst to review it"],
}
SAMPLES = {
    "Phishing": [
        "An employee received an email asking them to verify their bank account through a suspicious link.",
        "A text message claimed a parcel was held and asked the user to pay a fee on a fake website.",
        "Staff got an urgent email pretending to be the CEO requesting gift card purchases.",
        "A fake Microsoft 365 login page was emailed to users warning their password would expire.",
        "A caller posing as IT support asked an employee to share their one time password."],
    "Malware": [
        "A suspicious executable file was downloaded and started encrypting files on the computer.",
        "Antivirus detected a trojan hidden inside a cracked software installer.",
        "A laptop became very slow and an unknown process is mining cryptocurrency.",
        "Opening a macro enabled document installed spyware that records keystrokes.",
        "A worm is spreading from an infected USB drive to other machines on the network."],
    "Unauthorized Access": [
        "An unknown person logged into the company's internal system using stolen employee credentials.",
        "Logs show hundreds of failed password attempts followed by a successful admin login.",
        "A former employee used an old account to access confidential HR records.",
        "Someone from a foreign IP address accessed the database server at 3 AM without permission.",
        "An intern viewed restricted financial files by exploiting wrong access permissions."],
}
