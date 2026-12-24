import csv
import os

# ==================================
# SWYNEX TASK 2 - SENSOR SIMULATOR
# ==================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(BASE_DIR, "input", "practice-data.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(OUTPUT_DIR, "simulated-output.csv")
VALIDATION_FILE = os.path.join(OUTPUT_DIR, "validation-results.csv")

print("=" * 45)
print("SWYNEX TASK 2")
print("SIMULATED SENSOR MONITOR")
print("=" * 45)


# ==================================
# READ SENSOR DATA
# ==================================

def read_sensor_data():

    try:
        with open(INPUT_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        print("ERROR: Input file not found.")
        return None


# ==================================
# SENSOR THRESHOLD LOGIC
# ==================================

def process_sensor_data(records):

    results = []
    errors = []

    required_fields = [
        "sample_id", "timestamp", "sensor",
        "value", "threshold", "status"
    ]

    if not records:
        return results, ["Input data is empty or missing."]

    for row in records:

        if any(not row.get(field) for field in required_fields):
            errors.append("Missing or empty required field.")
            continue

        try:
            value = float(row["value"])
            threshold = float(row["threshold"])
        except ValueError:
            errors.append("Invalid numeric value.")
            continue

        if value < 0 or threshold < 0:
            errors.append("Constraint violation: negative value.")
            continue

        result = row.copy()

        if value > threshold:
            result["threshold_state"] = "ALERT"
        else:
            result["threshold_state"] = "NORMAL"

        results.append(result)

    return results, errors


# ==================================
# SAVE SIMULATOR OUTPUT
# ==================================

def save_output(records):

    if not records:
        return

    fields = list(records[0].keys())

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

    print("Simulator output saved successfully.")


# ==================================
# VALIDATION TESTS
# ==================================

def run_validation(data):

    tests = []

    # T01 - Normal input
    normal_results, normal_errors = process_sensor_data(data)

    tests.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "24 records processed without errors",
        "observed": f"{len(normal_results)} records processed, {len(normal_errors)} errors",
        "pass_fail": "PASS" if len(normal_results) == 24 and not normal_errors else "FAIL",
        "evidence": "Normal input processing"
    })

    # T02 - Empty input
    empty_results, empty_errors = process_sensor_data([])

    tests.append({
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "Empty input rejected",
        "observed": empty_errors[0] if empty_errors else "No error",
        "pass_fail": "PASS" if empty_errors else "FAIL",
        "evidence": "Empty input validation"
    })

    # T03 - Constraint violation
    invalid_data = [{
        "sample_id": "TEST-003",
        "timestamp": "2026-01-01T10:00:00Z",
        "sensor": "voltage",
        "value": "-10",
        "threshold": "50",
        "status": "open"
    }]

    invalid_results, invalid_errors = process_sensor_data(invalid_data)

    tests.append({
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Negative value rejected",
        "observed": invalid_errors[0] if invalid_errors else "No error",
        "pass_fail": "PASS" if invalid_errors and not invalid_results else "FAIL",
        "evidence": "Negative value validation"
    })

    return tests


# ==================================
# MAIN PROGRAM
# ==================================

def main():

    data = read_sensor_data()

    if data is None:
        return

    print("\nTotal input records:", len(data))

    results, errors = process_sensor_data(data)

    print("Successfully processed:", len(results))
    print("Rejected records:", len(errors))

    save_output(results)

    tests = run_validation(data)

    with open(VALIDATION_FILE, "w", newline="") as file:

        fields = [
            "test_id", "test_case", "expected",
            "observed", "pass_fail", "evidence"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(tests)

    print("\nVALIDATION RESULTS")

    for test in tests:
        print(test["test_id"], ":", test["pass_fail"])

    print("\nAll processing completed.")
    print("Check the output folder for generated files.")


if __name__ == "__main__":
    main()