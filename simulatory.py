import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)


def simulate_record(record):
    value = float(record["value"])
    threshold = float(record["threshold"])

    if threshold < 0:
        raise ValueError("threshold must be >= 0")

    state = "ALERT" if value > threshold else "NORMAL"

    result = record.copy()
    result["simulated_state"] = state

    return result


def simulate_records(records):
    if not records:
        raise ValueError("no records")

    return [simulate_record(record) for record in records]


# Read input data
with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Simulate firmware
results = simulate_records(records)

# Save simulation output
output_file = OUTPUT_DIR / "simulation-output.csv"

with open(output_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

# Validation tests
tests = []

def run_test(name, expected, test_function):
    try:
        observed = test_function()
    except Exception as error:
        observed = f"ERROR: {error}"

    tests.append({
        "test_case": name,
        "expected_result": expected,
        "observed_result": observed,
        "result": "PASS" if expected == observed else "FAIL"
    })


run_test(
    "Normal case",
    "NORMAL",
    lambda: simulate_record({
        "value": "42", "threshold": "60"
    })["simulated_state"]
)

run_test(
    "Empty input",
    "ERROR: no records",
    lambda: simulate_records([])
)

run_test(
    "Negative threshold",
    "ERROR: threshold must be >= 0",
    lambda: simulate_record({
        "value": "50", "threshold": "-5"
    })["simulated_state"]
)

# Save validation results
validation_file = OUTPUT_DIR / "validation-results.csv"

with open(validation_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "test_case",
            "expected_result",
            "observed_result",
            "result"
        ]
    )
    writer.writeheader()
    writer.writerows(tests)

print("Firmware simulation completed!")
print("Total records:", len(results))
print("Output saved:", output_file)
print("Validation saved:", validation_file)

for test in tests:
    print(test["test_case"], ":", test["result"])
