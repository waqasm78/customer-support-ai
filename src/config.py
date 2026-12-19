# config.py - constants shared by all modules.
from pathlib import Path

# The five fields every complaint must have.
REQUIRED_FIELDS = [
    "customer_id",
    "customer_name",
    "query_category",
    "complaint_priority",
    "complaint_text",
]

ALLOWED_CATEGORIES = [
    "Payment Issue",
    "Delivery Delay",
    "Product Defect",
    "Customer Service",
    "Account Problem",
]

ALLOWED_PRIORITIES = ["High", "Moderate", "Low"]

# Priority text -> number, so priorities can be sorted and compared.
PRIORITY_SCORES = {"High": 3, "Moderate": 2, "Low": 1}

# Build the default path from this file's location, so it works from any folder.
# config.py is in src, so the project folder is one level up.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DATA_FILE = PROJECT_ROOT / "data" / "raw" / "complaints.csv"

# ---- Ticket 3: classification word lists ----
# Words are lowercase with no apostrophes, because clean_text removes punctuation.
# Each category has a list of words or phrases. The category with the most
# matches wins.
CATEGORY_KEYWORDS = {
    "Payment Issue": [
        "charged", "charge", "payment", "refund", "billing",
        "invoice", "card", "deducted", "overcharged", "transaction",
    ],
    "Delivery Delay": [
        "delivery", "delivered", "late", "delay", "shipping",
        "parcel", "courier", "tracking", "arrived", "package",
    ],
    "Product Defect": [
        "broken", "defective", "damaged", "faulty", "cracked",
        "not working", "stopped working", "wrong item", "quality", "scratched",
    ],
    "Customer Service": [
        "support", "agent", "rude", "unhelpful", "ignored",
        "no reply", "representative", "hung up", "staff",
    ],
    "Account Problem": [
        "login", "log in", "password", "locked", "username",
        "reset", "sign in", "verification", "account",
    ],
}

# If any of these appear, the Python priority is High.
HIGH_WORDS = [
    "urgent", "immediately", "fraud", "charged twice", "still waiting",
    "never arrived", "locked out", "stolen", "unsafe", "cancel",
    "lawyer", "legal",
]

# If no High word appears but one of these does, the priority is Moderate.
MODERATE_WORDS = [
    "late", "delayed", "delay", "wrong", "damaged", "broken", "faulty",
    "not working", "no reply", "ignored", "cannot", "unable", "waiting",
    "refund", "overcharged", "reset",
]

# Words that mark a complaint as urgent (the urgent flag).
URGENT_WORDS = [
    "urgent", "immediately", "charged twice", "fraud", "still waiting",
]

# ---- Ticket 6: checks on the AI JSON file ----
# The only values allowed for "expectation" in ai_analysis.json.
ALLOWED_EXPECTATIONS = ["refund", "replacement", "apology", "fix", "other"]

# Phrases that may mean a reply promises something the complaint never stated.
# Python only warns about these. You decide if the reply is really a problem.
RISKY_PHRASES = [
    "guarantee", "within 24 hours", "within 48 hours",
    "will be refunded", "full refund", "compensation",
]

# Default place of the merged AI JSON file.
DEFAULT_AI_JSON_FILE = PROJECT_ROOT / "ai" / "outputs" / "ai_analysis.json"
