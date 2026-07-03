import requests
import threading
import time
import logging
from concurrent.futures import ThreadPoolExecutor

# ==========================
# Configuration
# ==========================

RATE_LIMIT = 1          # seconds
MAX_THREADS = 5

logging.basicConfig(
    filename="scan.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

print("=" * 55)
print("      SyntecxHub SQL Injection Scanner")
print("=" * 55)

target = input("\nEnter Target URL: ").strip()

# Example:
# http://127.0.0.1:5000/login

parameter = input("Enter Parameter Name (example: username): ").strip()

# ==========================
# Load Payloads
# ==========================

try:

    with open("payloads.txt", "r") as file:
        payloads = [line.strip() for line in file if line.strip()]

except:

    print("\nPayload file not found!")
    exit()

# ==========================
# Report
# ==========================

report = []

lock = threading.Lock()

# ==========================
# Scanner Function
# ==========================

def scan(payload):

    try:

        response = requests.get(
            target,
            params={parameter: payload},
            timeout=5
        )

        text = response.text.lower()

        vulnerable = False

        indicators = [

            "sql error",

            "syntax error",

            "sqlite",

            "mysql",

            "warning",

            "database error"

        ]

        for word in indicators:

            if word in text:

                vulnerable = True

                break

        with lock:

            print("-" * 50)

            print("Payload:", payload)

            print("Status :", response.status_code)

            if vulnerable:

                print("[!!!] Possible SQL Injection Found")

                report.append(
                    f"[VULNERABLE] Payload: {payload}"
                )

                logging.info(
                    f"Vulnerable -> {payload}"
                )

            else:

                print("[OK] No SQL Error Detected")

                report.append(
                    f"[SAFE] Payload: {payload}"
                )

                logging.info(
                    f"Safe -> {payload}"
                )

    except Exception as e:

        print("Error:", e)

    time.sleep(RATE_LIMIT)

# ==========================
# Run Threads
# ==========================

print("\nStarting Scan...\n")

with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:

    executor.map(scan, payloads)

# ==========================
# Save Report
# ==========================

with open("report.txt", "w") as file:

    file.write("=" * 50 + "\n")

    file.write("SQL Injection Scan Report\n")

    file.write("=" * 50 + "\n\n")

    for item in report:

        file.write(item + "\n")

print("\n" + "=" * 55)

print("Scan Finished!")

print("Report Saved -> report.txt")

print("Logs Saved -> scan.log")

print("=" * 55)