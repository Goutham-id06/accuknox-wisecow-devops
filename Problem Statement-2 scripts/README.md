# Problem Statement 2 — Python Automation Scripts

This folder contains the two Python automation scripts selected for Problem Statement 2:

1. System Health Monitoring
2. Application Health Checker

Both scripts use Python's standard library and were tested on an Amazon Linux EC2 instance.

## Requirements

- Linux operating system
- Python 3
- No third-party Python packages required

Run the commands below from the repository root.

## 1. System Health Monitoring

**File:** `system_health.py`

Monitors CPU utilization, memory utilization, disk utilization, and running process count. It compares each metric against configurable thresholds and reports warnings when a threshold is exceeded. Output is written to the terminal and, by default, to `system_health.log`.

### Run with default thresholds

```bash
python3 "Problem Statement-2 scripts/system_health.py"
```

Default alert thresholds:

| Metric | Default threshold |
|---|---:|
| CPU usage | 80% |
| Memory usage | 80% |
| Disk usage | 80% |
| Process count | 300 |

### Test alert handling

```bash
python3 "Problem Statement-2 scripts/system_health.py" --process-threshold 1
```

### Customize thresholds

```bash
python3 "Problem Statement-2 scripts/system_health.py" --cpu-threshold 75 --memory-threshold 80 --disk-threshold 85 --process-threshold 300
```

Exit codes: `0` = metrics within thresholds, `1` = alert raised, `2` = monitoring run could not complete.

## 2. Application Health Checker

**File:** `application_health.py`

Checks whether an HTTP/HTTPS endpoint responds as expected. It reports UP/DOWN status, HTTP response code, response time, and connection, URL, or timeout errors. The default expected HTTP status is `200`, with a default timeout of 5 seconds. An optional expected response-text check is supported. Results are written to the terminal and, by default, to `application_health.log`.

### Check the deployed application

```bash
python3 "Problem Statement-2 scripts/application_health.py" https://goutham.shop
```

### Test a failed endpoint

```bash
python3 "Problem Statement-2 scripts/application_health.py" http://127.0.0.1:9999
```

### Customize the check

```bash
python3 "Problem Statement-2 scripts/application_health.py" https://goutham.shop --expected-status 200 --timeout 10
```

Use `--expect-text` to require specific text in the response body. Exit codes: `0` = check succeeded, `1` = application is down or the response did not match expectations.

## Validation performed

Both scripts were tested on the project's Amazon Linux EC2 instance.

| Script | Test | Result |
|---|---|---|
| System health | Default thresholds | Metrics within configured thresholds |
| System health | Process threshold set to 1 | Alert raised; 103 processes exceeded the threshold |
| Application health | `https://goutham.shop` | UP, HTTP 200 |
| Application health | `http://127.0.0.1:9999` | DOWN, connection refused |

## Evidence

The `ScreenShots/` subfolder contains the screenshots for the two automation objectives.

## Notes

- Run these scripts on Linux. The system monitoring script reads Linux system information from `/proc`.
- Log files are generated at runtime in the current working directory unless another log-file path is supplied.
- These are lightweight assignment examples; production monitoring may require additional metrics, alert delivery, and centralized log collection.
