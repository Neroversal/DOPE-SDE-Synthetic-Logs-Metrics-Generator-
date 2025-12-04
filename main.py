"""
DOPE-SDE Synthetic Logs + Metrics Generator
Step 3B: Basic working generator
"""

import time
import json
import random
from datetime import datetime

# ---------------------------
# SIMPLE LOG GENERATOR
# ---------------------------

def generate_log():
    levels = ["INFO", "WARN", "ERROR", "DEBUG"]
    messages = [
        "User logged in",
        "User logged out",
        "Request received",
        "DB query executed",
        "Cache miss",
        "Cache hit",
        "Background job started",
        "Background job completed"
    ]

    log_entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "level": random.choice(levels),
        "message": random.choice(messages),
        "latency_ms": random.randint(5, 500),
        "user_id": random.randint(1000, 9999)
    }
    return log_entry

# ---------------------------
# MAIN LOOP
# ---------------------------

def main():
    print("Starting DOPE-SDE synthetic generator (basic mode)...")
    try:
        while True:
            log = generate_log()
            print(json.dumps(log))     # Output as JSON log line
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nGenerator stopped.")


if __name__ == "__main__":
    main()
