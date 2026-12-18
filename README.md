# SWYNEX Internship – Task 2
## Project: Sensor Monitor (Simulated Firmware)

**Name:** Roushan Kumar  
**Task:** Task 2 – Simulate Firmware  
**Project Title:** Sensor Monitor (Simulated)

### 1. Project Overview
This project simulates basic sensor-monitoring firmware using Python. It processes sensor readings from a CSV dataset and determines whether the sensor status is NORMAL or ALERT based on a specified threshold.

### 2. Objectives
- Simulate sensor-monitoring firmware.
- Process sensor readings from the supplied dataset.
- Generate NORMAL and ALERT states.
- Validate the simulation using test cases.
- Save the generated results for verification.

### 3. Tools and Technologies
- Python
- Visual Studio Code
- CSV Dataset
- JSON Input

### 4. Project Structure
- `input/` – Supplied input files and datasets.
- `output/` – Generated simulation and validation results.
- `evidence/` – Screenshots of simulation and testing.
- `simulatory.py` – Main Python simulation program.
- `README.md` – Project documentation.

### 5. Working Principle
The Python program reads sensor records from `practice-data.csv`.

For each record:
1. It reads the sensor value.
2. It reads the corresponding threshold.
3. It checks whether the threshold is valid.
4. If the sensor value is greater than the threshold, the state becomes ALERT.
5. Otherwise, the state becomes NORMAL.

A negative threshold is treated as invalid.

### 6. Execution
Run the following command in the VS Code terminal:

```bash
python simulatory.py
```

### 7. Simulation Results
The simulation was executed successfully.

- Total records processed: 24
- Simulation output generated successfully.
- Validation results generated successfully.

### 8. Validation and Testing

The following test cases passed:

| Test Case | Result |
|---|---|
| Normal case | PASS |
| Empty input | PASS |
| Negative threshold | PASS |

### 9. Output Files
The program generates:

- `output/simulation-output.csv`
- `output/validation-results.csv`

### 10. Assumptions and Limitations
- The project uses simulated sensor data rather than a physical sensor.
- Sensor readings are processed from the supplied dataset.
- The threshold is assumed to be a valid numerical value and must not be negative.
- The simulation demonstrates basic monitoring logic and does not represent real-time hardware operation.

### 11. Conclusion
The Sensor Monitor simulation was completed successfully using Python. The program processed 24 records, generated output files, and passed the listed validation tests.

This project demonstrates basic firmware simulation, sensor-data processing, threshold checking, and validation using Python.