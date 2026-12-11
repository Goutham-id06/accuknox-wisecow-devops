# Python Automation Scripts

This directory contains two Python scripts completed for **Problem Statement 2** of the DevOps assignment. Both scripts use Python's standard library and were tested on an Amazon Linux EC2 instance.

## Requirements

- Linux operating system
- Python 3
- No third-party Python packages required

Run the commands from the repository root.

## 1. System Health Monitoring

**File:** `system_health.py`

Monitors key Linux system metrics:

- CPU utilization (sampled over a configurable interval)
- Memory utilization
- Disk utilization for a selected filesystem path
- Running process count

The script compares the metrics against configurable thresholds and logs a warning when a threshold is exceeded. It writes output to the terminal and, by default, to `system_health.log`.

### Run with default thresholds

```bash
python3 scripts/system_health.py
```

Default alert thresholds:

| Metric | Default threshold |
|---|---:|
| CPU usage | 80% |
| Memory usage | 80% |
| Disk usage | 80% |
| Process count | 300 |

### Test alert handling

Set the process threshold to 1 to deliberately trigger an alert on a typical Linux host:

```bash
python3 scripts/system_health.py --process-threshold 1
```

### Customize thresholds

```bash
python3 scripts/system_health.py --cpu-threshold 75 --memory-threshold 80 --disk-threshold 85 --process-threshold 300
```

The script exits with status code `0` when metrics are within thresholds, `1` when an alert is raised, and `2` if the monitoring run cannot complete.

## 2. Application Health Checker

**File:** `application_health.py`

Checks whether an HTTP/HTTPS application endpoint is responding as expected. It reports:

- Application status (`UP` or `DOWN`)
- HTTP response status
- Response time
- Connection, URL, and timeout errors

The default expected HTTP status is `200`, and the default timeout is 5 seconds. An optional expected response-text check is also supported. Results are written to the terminal and, by default, to `application_health.log`.

### Check the deployed Wisecow application

```bash
python3 scripts/application_health.py https://goutham.shop
```

### Check an endpoint expected to be unavailable

```bash
python3 scripts/application_health.py http://127.0.0.1:9999
```

### Customize the check

```bash
python3 scripts/application_health.py https://goutham.shop --expected-status 200 --timeout 10
```

You can also pass `--expect-text` followed by text that must appear in the response body.

The script exits with status code `0` when the application check succeeds and `1` when the application is down or the response does not match expectations.

## Validation performed

Both scripts were executed on the project's Amazon Linux EC2 server.

| Script | Test | Observed result |
|---|---|---|
| System health | Default thresholds | Metrics reported within configured thresholds |
| System health | Process threshold set to 1 | Warning raised because 103 processes exceeded the threshold |
| Application health | `https://goutham.shop` | `UP`, HTTP 200 |
| Application health | `http://127.0.0.1:9999` | `DOWN`, connection refused |

## Notes

- Run these scripts on Linux. The system monitoring script reads Linux system information from `/proc`.
- The log files are generated at runtime in the current working directory unless a different log-file path is supplied.
- These scripts are lightweight assignment examples; production monitoring may require additional metrics, alert delivery, and centralized log collection.
