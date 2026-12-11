# Problem Statement 2 — Python Automation Scripts

This folder contains the two Python scripts selected for Problem Statement 2. They are written with beginner-friendly Python concepts such as variables, functions, loops, `if/else`, and `try/except`.

Both scripts were tested on an Amazon Linux EC2 instance.

## Requirements

- Linux operating system
- Python 3
- No third-party Python packages required

Run the commands from the repository root.

## 1. System Health Monitoring

**File:** `system_health.py`

This script checks four basic system details:

- CPU usage
- Memory usage
- Disk usage
- Number of running processes

It compares the results with simple fixed limits (80% for CPU, memory and disk; 300 processes). If a value is above its limit, it prints a warning. It also saves the output in `system_health.log`.

### Run the script

```bash
python3 "Problem Statement-2 scripts/system_health.py"
```

### How it works

1. Reads CPU information from Linux `/proc/stat`.
2. Reads memory information from `/proc/meminfo`.
3. Uses Python's `shutil` module to check disk usage.
4. Counts numbered process folders inside `/proc`.
5. Prints the results and warns if a limit is exceeded.

## 2. Application Health Checker

**File:** `application_health.py`

This script checks whether a website is responding. It displays:

- UP or DOWN status
- HTTP status code
- Response time
- A short message about the result

It saves each result in `application_health.log`.

### Check the deployed application

```bash
python3 "Problem Statement-2 scripts/application_health.py" https://goutham.shop
```

### Test an unavailable application

```bash
python3 "Problem Statement-2 scripts/application_health.py" http://127.0.0.1:9999
```

### How it works

1. Gets the website URL from the command line.
2. Sends a request to the website.
3. Measures how long the response takes.
4. Uses `try/except` to handle connection and HTTP errors.
5. Prints and saves the result.

## Validation performed

Both scripts were tested on the project's Amazon Linux EC2 instance.

| Script | Test | Result |
|---|---|---|
| System health | Normal run | Metrics reported within configured limits |
| System health | Alert check | Warning triggered when the process limit was set to 1 in the earlier test |
| Application health | `https://goutham.shop` | UP, HTTP 200 |
| Application health | `http://127.0.0.1:9999` | DOWN, connection refused |

## Evidence

The `ScreenShots/` subfolder contains the screenshots for the two automation objectives.

## Notes

- These scripts are intended to run on Linux. The system health script reads information from Linux's `/proc` directory.
- Log files are created in the directory where you run the commands.
- The system health thresholds are intentionally kept simple and are written directly in the script.
