# Task 02 — Simulate Firmware
**Embedded Systems Internship | Swynex Technologies | Curriculum V2**

## 1. Project summary
This project implements a software-only sensor monitor. It reads the supplied synthetic practice CSV, simulates each sensor read, compares the numeric reading with its threshold, and writes a processed CSV output.

## 2. Files
- `simulator.py` — Python simulator source code.
- `practice-data.csv` — original supplied 24-record input (preserved).
- `data-dictionary.csv` — supplied field descriptions.
- `simulated-output.csv` — generated output from the supplied input.
- `validation-template-original.csv` — untouched supplied validation template.
- `validation-results.csv` — completed validation results.
- `validation/` — synthetic edge-case input and captured test logs.
- `normal-run-evidence.txt` — output from the normal run.
- `mock-input.json` — supplied mock input, preserved for reference.
- `task-brief.pdf`, `learning-guide.pdf`, `submission-checklist.pdf` — supplied assignment documents.

## 3. Tools and setup
- Python 3.8 or later
- Standard Python libraries only (`csv`, `argparse`, `pathlib`, `sys`)
- No additional package installation is required.

Open a terminal in this folder and run:
```bash
python simulator.py --input practice-data.csv --output simulated-output.csv
```
On Windows, `py` can be used instead of `python`:
```bash
py simulator.py --input practice-data.csv --output simulated-output.csv
```

## 4. Simulated read and threshold logic
For each input record:
1. Read `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status`.
2. Validate required fields, supported sensor name, numeric values, and non-negative `value` and `threshold`.
3. Copy the input `value` into the output field `simulated_read`.
4. Set `threshold_state` using this rule:
   - `ALERT` when `value > threshold`.
   - `NORMAL` when `value <= threshold`.
5. Preserve the original `status` field unchanged.

The threshold comparison is strictly greater-than. A reading equal to the threshold is `NORMAL`.

## 5. Input fields and units
The supplied data dictionary identifies `sample_id` as a synthetic identifier, `timestamp` as ISO date/time, and `sensor` as a fictional sensor label. It describes `value` and `threshold` as fictional practice values but does not specify physical units. Therefore, this implementation does not invent or convert units; it compares each value with its paired threshold as supplied.

Supported sensor labels are `voltage`, `current`, and `temperature`, matching the supplied practice data.

## 6. Validation
Three validation scenarios are executed and recorded in `validation-results.csv`:
- **T01 Normal input:** supplied 24-row practice file is processed and the output state is checked against the threshold rule.
- **T02 Empty input:** an empty CSV is rejected with a clear error.
- **T03 Constraint violation:** a synthetic record with a negative threshold is rejected.

Captured command output is stored in `normal-run-evidence.txt` and the `validation/` folder. A test is marked PASS only when the observed result matches the expected result.

## 7. Assumptions
- The project is a simulation only; it does not connect to a physical sensor, microcontroller, network, or production system.
- The input `status` field is source metadata and is preserved; it is not used to determine `threshold_state`.
- Threshold state is independently calculated from `value` and `threshold`.
- The supplied practice values are synthetic and no real student/customer data is used.

## 8. Limitations
- No hardware timing, ADC conversion, calibration, electrical units, or sensor noise is modeled.
- There is no hysteresis or debounce logic; a reading crossing the threshold changes state immediately.
- Each row is evaluated independently; no historical state is retained between readings.
- The assignment data dictionary does not define units or sensor-specific threshold ranges.

## 9. Original-to-output workflow
`practice-data.csv` (original input) → `simulator.py` (validation + simulated read + threshold comparison) → `simulated-output.csv` (processed output) → `validation-results.csv` and evidence logs.

## 10. Reproducibility
Run the command in Section 3. The output should contain 24 data rows and the same six original fields plus `simulated_read` and `threshold_state`.
