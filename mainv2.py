#!/usr/bin/env python3

"""
DOPE-SDE Synthetic Logs + Metrics Generator
V2: Logs + Prometheus metrics endpoint
"""

import time
import json
import random
from datetime import datetime

from prometheus_client import (
    start_http_server,
    Counter,
    Histogram,
    Gauge,
)

# ---------------------------
# PROMETHEUS METRICS
# ---------------------------

REQUEST_COUNT = Counter(
    "dope_requests_total",
    "Total number of synthetic requests",
    ["endpoint", "method", "status_code"],
)

REQUEST_LATENCY = Histogram(
    "dope_request_latency_seconds",
    "Synthetic request latency in seconds",
    ["endpoint"],
)

CPU_USAGE = Gauge(
    "dope_cpu_usage_percent",
    "Synthetic CPU usage percent (simulated)",
)

ERROR_RATE = Gauge(
    "dope_error_rate_percent",
    "Synthetic error rate percent (simulated)",
)


# ---------------------------
# LOG GENERATION
# ---------------------------

ENDPOINTS = ["/login", "/logout", "/search", "/checkout", "/profile"]
LEVELS = ["INFO", "WARN", "ERROR", "DEBUG"]
MESSAGES = [
    "User logged in",
    "User logged out",
    "Request received",
    "DB query executed",
    "Cache miss",
    "Cache hit",
    "Background job started",
    "Background job completed",
]


def generate_request():
    """Generate a synthetic request + metrics-friendly fields."""
    endpoint = random.choice(ENDPOINTS)
    method = "GET"
    # Bias toward 200, occasional 500s
    status = random.choices([200, 500], weights=[0.9, 0.1])[0]
    latency_ms = random.randint(5, 800)
    level = random.choice(LEVELS)
    message = random.choice(MESSAGES)
    user_id = random.randint(1000, 9999)

    return {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "endpoint": endpoint,
        "method": method,
        "status": status,
        "latency_ms": latency_ms,
        "level": level,
        "message": message,
        "user_id": user_id,
    }


def update_metrics(event: dict) -> None:
    """Push this event into Prometheus metrics."""
    endpoint = event["endpoint"]
    method = event["method"]
    status = str(event["status"])
    latency_seconds = event["latency_ms"] / 1000.0

    # Counters & histograms
    REQUEST_COUNT.labels(
        endpoint=endpoint,
        method=method,
        status_code=status,
    ).inc()

    REQUEST_LATENCY.labels(endpoint=endpoint).observe(latency_seconds)

    # Simulated gauges (CPU + error rate)
    CPU_USAGE.set(random.uniform(5, 95))

    # Error rate: simple approximation based on recent status
    if event["status"] >= 500:
        ERROR_RATE.set(random.uniform(10, 40))
    else:
        ERROR_RATE.set(random.uniform(0, 5))


# ---------------------------
# MAIN LOOP
# ---------------------------

def main():
    # Start Prometheus HTTP server on port 8000
    metrics_port = 8000
    start_http_server(metrics_port)
    print(f"[DOPE-SDE] Prometheus metrics exposed on :{metrics_port}/metrics")

    print("[DOPE-SDE] Starting synthetic logs + metrics generator...")
    try:
        while True:
            event = generate_request()
            update_metrics(event)

            # Print JSON log line (stdout)
            print(json.dumps(event))

            time.sleep(1)  # 1 event per second for now
    except KeyboardInterrupt:
        print("\n[DOPE-SDE] Generator stopped.")


if __name__ == "__main__":
    main()
