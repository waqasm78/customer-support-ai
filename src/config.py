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
