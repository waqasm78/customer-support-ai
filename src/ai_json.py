import json
from config import ALLOWED_EXPECTATIONS, RISKY_PHRASES


def load_json(path):
    """Read a JSON file and return the parsed data.

    Handles missing files and invalid JSON with friendly messages.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: The file {path} was not found.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: The file {path} is not valid JSON: {e}")
        return None


def validate_ai_json(data, valid_ids):
    """Validate the structure and content of the AI JSON data.

    Returns a list of problem descriptions. Each problem is a string.
    """
    problems = []

    # Check that the four top‑level keys exist
    required_keys = {"complaints", "recurring_concerns", "improvement_areas", "recommendations"}
    try:
        missing = required_keys - set(data.keys())
        if missing:
            problems.append(f"Missing top‑level keys: {', '.join(missing)}")
    except Exception as e:
        problems.append(f"Error checking keys: {e}")

    if "complaints" not in data:
        problems.append("Key 'complaints' is missing.")
    else:
        complaints = data["complaints"]
        # Gather IDs found in complaints
        complaint_ids = []
        expectation_counts = {}
        for idx, c in enumerate(complaints, start=1):
            # Check each complaint has required keys
            try:
                cid = c["customer_id"]
                exp = c["expectation"]
                resp = c["suggested_response"]
            except KeyError as e:
                problems.append(f"Complaint {idx}: missing key {e}")
                continue

            # ID must be real (present in valid_ids) and appear once
            if cid not in valid_ids:
                problems.append(f"Complaint {idx}: customer_id '{cid}' is not a valid ID.")
            else:
                complaint_ids.append(cid)

            # Expectation must be allowed
            if exp not in ALLOWED_EXPECTATIONS:
                problems.append(f"Complaint {idx}: expectation '{exp}' is not allowed.")
            else:
                expectation_counts[exp] = expectation_counts.get(exp, 0) + 1

            # suggested_response must be non‑empty and 40‑400 chars
            if not resp or not isinstance(resp, str):
                problems.append(f"Complaint {idx}: suggested_response is empty or not a string.")
            else:
                if len(resp) < 40 or len(resp) > 400:
                    problems.append(f"Complaint {idx}: suggested_response length {len(resp)} is not between 40 and 400.")

            # Store for later checks
            # (we already validated ID and expectation)

        # Check that all valid IDs appear exactly once and none are missing
        unique_ids = set(complaint_ids)
        if len(unique_ids) != len(complaint_ids):
            problems.append("Some customer_id values are duplicated in complaints.")
        if set(valid_ids) != unique_ids:
            missing_ids = set(valid_ids) - unique_ids
            problems.append(f"Missing customer IDs in complaints: {', '.join(missing_ids)}")

        # Expectation counts (optional info, can be reported later)
        # _ = expectation_counts

    # Check recurring_concerns
    try:
        rc = data["recurring_concerns"]
    except KeyError:
        problems.append("Missing key 'recurring_concerns'.")
    else:
        if not rc:
            problems.append("recurring_concerns list is empty.")
        else:
            for item in rc:
                try:
                    concern_text = item["concern"]
                    ids = item["customer_ids"]
                except KeyError as e:
                    problems.append(f"recurring concern item missing key {e}")
                    continue
                # At least two real IDs
                real_ids = [i for i in ids if i in valid_ids]
                if len(real_ids) < 2:
                    problems.append(
                        f"recurring concern '{concern_text}' has fewer than 2 real IDs (got {len(real_ids)})."
                    )

    # Check improvement_areas
    try:
        ia = data["improvement_areas"]
    except KeyError:
        problems.append("Missing key 'improvement_areas'.")
    else:
        if not ia:
            problems.append("improvement_areas list is empty.")

    # Check recommendations
    try:
        rec = data["recommendations"]
    except KeyError:
        problems.append("Missing key 'recommendations'.")
    else:
        if not rec:
            problems.append("recommendations list is empty.")

    return problems


def find_risky_replies(data):
    """Return a list of warnings for suggested replies that contain risky phrases.

    Each warning is a string describing the issue.
    """
    warnings = []
    complaints = data.get("complaints", [])
    for c in complaints:
        resp = c.get("suggested_response", "")
        if not isinstance(resp, str):
            continue
        for phrase in RISKY_PHRASES:
            if phrase.lower() in resp.lower():
                warnings.append(
                    f"Risky phrase '{phrase}' found in reply for {c.get('customer_id')}."
                )
                break  # one warning per complaint enough
    return warnings


def count_expectations(data):
    """Return a dictionary mapping each allowed expectation to its count."""
    counts = {exp: 0 for exp in ALLOWED_EXPECTATIONS}
    for c in data.get("complaints", []):
        exp = c.get("expectation")
        if exp in counts:
            counts[exp] += 1
    return counts
