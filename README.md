# SWYNEX TECHNOLOGIES
# EMBEDDED SYSTEMS INTERNSHIP – TASK 02

## SIMULATED SENSOR MONITOR
### Python-Based Sensor Data Processing, Threshold Detection and Validation

---

## 1. PROJECT OVERVIEW

The **Simulated Sensor Monitor** is a Python-based software simulation project developed as part of Task 02 of the Embedded Systems Internship at **Swynex Technologies**.

The project demonstrates the fundamental working principles of an embedded sensor monitoring system without requiring physical sensors or microcontroller hardware.

In embedded systems, sensors collect information from the surrounding environment and convert physical parameters into data that can be processed by a controller or monitoring application. This data is analysed to identify abnormal conditions and determine whether the monitored system is operating within predefined limits.

This project implements a similar monitoring process using predefined sensor datasets.

The system reads sensor records from CSV files, validates the input data, processes numerical readings, compares sensor values against their corresponding thresholds, and classifies each valid record as either NORMAL or ALERT.

The simulation supports three sensor categories:

- Voltage Sensor
- Current Sensor
- Temperature Sensor

Additionally, the project implements input validation, numerical verification, constraint checking, error handling, and automated test execution.

The complete implementation demonstrates how basic sensor monitoring logic can be developed, tested, and validated using Python before integrating it with physical embedded hardware.

---

## 2. PROBLEM STATEMENT

Sensor monitoring systems require accurate data processing to identify abnormal operating conditions.

However, sensor datasets may contain missing values, invalid numerical entries, negative readings, or values that exceed predefined thresholds.

Without proper validation and monitoring mechanisms, incorrect data may affect the reliability of the system.

Therefore, this project develops a software-based sensor monitoring simulator that processes predefined sensor records, identifies invalid inputs, performs threshold comparison, rejects constraint violations, and generates structured monitoring reports.

---

## 3. PROJECT OBJECTIVES

The main objectives of this project are:

1. To develop a Python-based simulated sensor monitoring system.
2. To read and process structured sensor records from CSV files.
3. To represent multiple categories of sensor readings.
4. To validate required input fields.
5. To perform numerical conversion and verification.
6. To identify negative sensor values and threshold values.
7. To implement threshold-based monitoring logic.
8. To classify sensor readings into NORMAL and ALERT states.
9. To detect empty or invalid input data.
10. To generate structured sensor output files.
11. To implement automated validation test cases.
12. To evaluate the correctness of the implemented processing logic.

---

## 4. TECHNOLOGIES AND TOOLS USED

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CSV Module | Reading and writing sensor datasets |
| OS Module | File and directory management |
| JSON | Additional mock input data representation |
| Visual Studio Code | Development environment |
| CSV Files | Input datasets and generated reports |

**Hardware Requirement:** Not required. The project uses software-based sensor simulation.

### Python Libraries

**CSV Module:** Used to read sensor records using `csv.DictReader()` and generate output files using `csv.DictWriter()`.

**OS Module:** Used to manage file paths, identify project directories, and automatically create the output directory when necessary.

---

## 5. SENSOR DATA SPECIFICATION

The system processes predefined sensor records containing six important fields.

| Field | Description |
|---|---|
| sample_id | Unique identifier for each sensor record |
| timestamp | Date and time of the sensor record |
| sensor | Type of sensor |
| value | Recorded sensor reading |
| threshold | Corresponding threshold value |
| status | Existing sensor record status |

### Sensor Categories

**1. Voltage Sensor**

Represents simulated electrical voltage readings. The recorded value is compared with its corresponding threshold to identify whether it exceeds the defined limit.

**2. Current Sensor**

Represents simulated electrical current readings. The system checks the current value against its threshold and identifies abnormal readings.

**3. Temperature Sensor**

Represents simulated temperature readings. The system monitors the temperature value and identifies readings that exceed the predefined threshold.

All sensor readings used in this project are predefined practice values and are not obtained from physical sensors.

### Sample Input Data

```csv
sample_id,timestamp,sensor,value,threshold,status
SAMPLE-0001,2026-01-01T08:00:00Z,voltage,42,60,open
SAMPLE-0002,2026-01-01T09:00:00Z,current,14,57,open
SAMPLE-0003,2026-01-01T10:00:00Z,temperature,71,56,pending
SAMPLE-0004,2026-01-01T11:00:00Z,voltage,87,48,pending
```

The complete practice dataset contains 24 sensor records.

---

## 6. SYSTEM WORKING PRINCIPLE

The system follows a sequential data processing approach.

### Processing Workflow

1. Initialize the input and output file paths.
2. Read the sensor dataset from the input CSV file.
3. Load the records using Python's CSV module.
4. Verify the availability of all required fields.
5. Convert sensor readings and threshold values into numerical formats.
6. Reject invalid numerical entries.
7. Check for negative sensor readings and thresholds.
8. Compare valid sensor readings with their corresponding thresholds.
9. Assign NORMAL or ALERT status to each processed record.
10. Store successfully processed records.
11. Generate the simulated sensor output CSV file.
12. Execute predefined validation test cases.
13. Generate the validation results CSV file.

### System Flow

```text
        START
          |
          v
   Read Input CSV
          |
          v
   Validate Input Data
          |
          v
   Numerical Conversion
          |
          v
   Constraint Checking
          |
          v
   Threshold Comparison
          |
          v
   NORMAL / ALERT
          |
          v
   Store Valid Records
          |
          v
   Generate Output CSV
          |
          v
   Execute Validation Tests
          |
          v
   Generate Validation Report
          |
          v
         END
```

---

## 7. THRESHOLD DETECTION LOGIC

Threshold comparison is the primary monitoring operation implemented in this project.

Each sensor reading is compared with its corresponding predefined threshold.

Let:

- V = Sensor Reading
- T = Threshold Value

The monitoring condition is:

\[
S =
\begin{cases}
ALERT, & V > T\\
NORMAL, & V \leq T
\end{cases}
\]

### Python Implementation

```python
if value > threshold:
    result["threshold_state"] = "ALERT"
else:
    result["threshold_state"] = "NORMAL"
```

### Example Results

| Sensor | Value | Threshold | Result |
|---|---:|---:|---|
| Voltage | 42 | 60 | NORMAL |
| Current | 59 | 42 | ALERT |
| Temperature | 71 | 56 | ALERT |
| Voltage | 87 | 48 | ALERT |
| Temperature | 17 | 48 | NORMAL |

When the sensor reading exceeds the threshold, the system assigns ALERT. Otherwise, it assigns NORMAL.

The original `status` field is preserved, and the calculated monitoring result is stored separately using `threshold_state`.

---

## 8. PYTHON IMPLEMENTATION

The complete Python program is divided into independent functions to make the implementation easier to understand and maintain.

### 8.1 Importing Required Libraries

The project uses the following modules:

```python
import csv
import os
```

- `csv` handles structured data reading and writing.
- `os` handles file paths and directory creation.

### 8.2 Reading Sensor Data

The `read_sensor_data()` function reads the input dataset.

It uses `csv.DictReader()` to access records through their column names.

The function also handles missing input files using `FileNotFoundError`.

### 8.3 Processing Sensor Data

The `process_sensor_data()` function performs the main monitoring operations.

It maintains two lists:

- `results` – Stores successfully processed records.
- `errors` – Stores error messages for rejected records.

The function performs:

- Required-field verification.
- Numerical conversion.
- Negative-value checking.
- Threshold comparison.
- NORMAL and ALERT classification.

Invalid records are excluded from the processed results.

### 8.4 Saving Simulator Output

The `save_output()` function generates the `simulated-output.csv` file.

It uses `csv.DictWriter()` to write the processed sensor records, including the additional `threshold_state` field.

### 8.5 Automated Validation

The `run_validation()` function implements three test cases to verify the system's behaviour.

It records the expected result, observed result, PASS/FAIL status, and supporting evidence.

### 8.6 Main Program Execution

The `main()` function coordinates the entire application.

It performs input reading, data processing, output generation, validation execution, and terminal reporting.

---

## 9. DATA VALIDATION AND ERROR HANDLING

Input validation is an important part of the monitoring system.

The project implements the following validation mechanisms:

**1. Empty Input Validation**

Checks whether the complete input dataset is empty. Empty input is rejected with an appropriate error message.

**2. Required Field Validation**

Verifies the availability of all six required fields in every sensor record.

**3. Numerical Validation**

Converts sensor values and threshold values into floating-point numbers. Invalid numerical entries are rejected.

**4. Negative Value Validation**

Checks whether the sensor value or threshold is negative. Negative values are rejected as constraint violations.

**5. File Availability Validation**

Uses exception handling to identify a missing input CSV file and display an error message.

These checks help ensure that only records satisfying the implemented validation conditions are processed successfully.

---

## 10. AUTOMATED TESTING AND VALIDATION

Three predefined test cases are implemented to verify the processing logic.

### T01 – Normal Input Test

**Objective:** Verify whether the system processes the complete valid sensor dataset.

**Input:** 24 sensor records.

**Expected Result:** All 24 records should be processed without errors.

**Observed Result:**
- Total records: 24
- Successfully processed: 24
- Rejected records: 0

**Status: PASS**

### T02 – Missing or Empty Input Test

**Objective:** Verify whether the system identifies an empty input dataset.

**Input:** Empty record collection.

**Expected Result:** Empty input should be rejected.

**Observed Result:**

```text
Input data is empty or missing.
```

**Status: PASS**

### T03 – Constraint Violation Test

**Objective:** Verify whether the system rejects negative sensor values.

**Input:**
- Sensor: Voltage
- Value: -10
- Threshold: 50

**Expected Result:** Negative sensor values should be rejected.

**Observed Result:**

```text
Constraint violation: negative value.
```

**Status: PASS**

### Validation Summary

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal Input | PASS |
| T02 | Empty Input | PASS |
| T03 | Constraint Violation | PASS |

**Total Test Cases:** 3

**Passed:** 3

**Failed:** 0

**Validation Success Rate:** 100%

All three implemented validation test cases passed successfully.

---

## 11. GENERATED OUTPUT FILES

The system generates two important output files.

### 11.1 Simulated Output – simulated-output.csv

This file contains all successfully processed sensor records.

The generated file includes:

- sample_id
- timestamp
- sensor
- value
- threshold
- status
- threshold_state

The additional `threshold_state` field represents the calculated monitoring result.

**Sample Output:**

```csv
sample_id,sensor,value,threshold,threshold_state
SAMPLE-0001,voltage,42,60,NORMAL
SAMPLE-0002,current,14,57,NORMAL
SAMPLE-0003,temperature,71,56,ALERT
SAMPLE-0004,voltage,87,48,ALERT
```

The complete generated file contains 24 processed records.

### 11.2 Validation Results – validation-results.csv

This file contains the results of the three implemented test cases.

It includes:

- test_id
- test_case
- expected
- observed
- pass_fail
- evidence

The file provides a structured record of the validation process and its results.

---

## 12. EXECUTION RESULTS

The project was executed successfully using the integrated terminal in Visual Studio Code.

### Actual Terminal Output

```text
=============================================
SWYNEX TASK 2
SIMULATED SENSOR MONITOR
=============================================

Total input records: 24
Successfully processed: 24
Rejected records: 0

Simulator output saved successfully.

VALIDATION RESULTS

T01 : PASS
T02 : PASS
T03 : PASS

All processing completed.
Check the output folder for generated files.
```

### Execution Analysis

- Total input records: 24
- Successfully processed records: 24
- Rejected records: 0
- Simulated output generated successfully.
- Validation results generated successfully.
- T01: PASS
- T02: PASS
- T03: PASS

The complete processing and validation sequence was executed successfully.

---

## 13. KEY FEATURES

- Python-based sensor monitoring simulation.
- Support for voltage, current, and temperature sensor categories.
- CSV-based input data processing.
- Automatic threshold comparison.
- NORMAL and ALERT classification.
- Required-field validation.
- Numerical data validation.
- Negative-value constraint checking.
- Empty-input detection.
- Missing-file exception handling.
- Automatic output directory creation.
- Structured CSV report generation.
- Automated validation test execution.

---

## 14. EMBEDDED SYSTEMS CONCEPTS LEARNED

Through this project, the following concepts were explored:

**Sensor Data Representation:** Understanding how sensor readings can be represented as structured digital data.

**Data Processing:** Learning how predefined sensor information can be read, processed, and analysed using Python.

**Threshold-Based Monitoring:** Understanding how predefined limits help identify abnormal sensor conditions.

**Input Validation:** Learning the importance of checking sensor data before processing.

**Error Handling:** Implementing mechanisms to handle missing files, invalid numerical entries, and negative values.

**Modular Programming:** Organizing the program into independent functions for better readability and maintainability.

**Automated Testing:** Designing test cases and verifying expected system behaviour.

**Data Logging:** Generating structured CSV files to maintain processed sensor information and validation results.

---

## 15. APPLICATION AREAS

The concepts implemented in this project can be extended to:

- Industrial sensor monitoring systems.
- Voltage and current monitoring applications.
- Temperature monitoring systems.
- Smart energy monitoring.
- IoT-based sensor monitoring.
- Equipment condition monitoring.
- Automated threshold-based alert systems.

These represent potential applications of the demonstrated concepts and are not physical deployments completed in this project.

---

## 16. FUTURE ENHANCEMENTS

The current simulation can be extended with additional embedded systems functionalities.

Possible improvements include:

1. Integration with ESP32 or Arduino hardware.
2. Real-time acquisition of sensor readings.
3. Physical voltage, current, and temperature sensor integration.
4. Graphical representation of sensor values.
5. Configurable thresholds for individual sensors.
6. Advanced sensor fault detection.
7. Real-time monitoring dashboards.
8. IoT-based remote monitoring.
9. Cloud-based sensor data storage.
10. Notification mechanisms for abnormal sensor conditions.

These improvements can extend the existing software simulation into a more comprehensive embedded and IoT monitoring application.

---

## 17. CONCLUSION

The **Simulated Sensor Monitor** project was successfully developed and executed as part of Task 02 of the Swynex Technologies Embedded Systems Internship.

The project demonstrates a software-based approach to embedded sensor monitoring using Python. It processes predefined voltage, current, and temperature sensor records, performs input validation, verifies numerical constraints, compares sensor readings against their corresponding thresholds, and generates NORMAL or ALERT classifications.

The system successfully processed all 24 input records without rejecting any records from the normal practice dataset.

The automated validation module also successfully completed all three test cases covering normal input, empty input, and negative-value constraint validation.

Both the simulated sensor output and validation results files were generated successfully.

Through this project, practical knowledge was gained in Python programming, sensor data processing, threshold detection, input validation, error handling, automated testing, and structured data reporting.

Overall, this task provided a strong foundation for understanding the software-level operations involved in embedded sensor monitoring and the development of reliable sensor data processing applications.

---

## 18. INTERNSHIP DETAILS

**Organization:** Swynex Technologies

**Internship Domain:** Embedded Systems

**Task Number:** Task 02

**Project Title:** Simulated Sensor Monitor

**Programming Language:** Python

**Development Environment:** Visual Studio Code

**Input Data Format:** CSV

**Output Data Format:** CSV

**Implementation Type:** Software-Based Simulation

**Total Input Records:** 24

**Successfully Processed:** 24

**Rejected Records:** 0

**Validation Test Cases:** 3

**Validation Result:** 3/3 PASS

**Project Status:** Successfully Completed

---

## AUTHOR

Developed as part of the Embedded Systems Internship at **Swynex Technologies**.

**Task 02 – Simulated Sensor Monitor**

A practical implementation of sensor data processing, threshold detection, input validation, and automated testing using Python.
