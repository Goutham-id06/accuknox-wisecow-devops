#!/usr/bin/env python3
"""Monitor Linux CPU, memory, disk usage, and process count."""

import argparse
import logging
import os
import shutil
import sys
import time


def configure_logging(log_file):
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file))
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        handlers=handlers,
    )


def cpu_usage(sample_seconds):
    """Calculate CPU usage from Linux /proc/stat over a sampling interval."""
    def read_counters():
        with open("/proc/stat", "r", encoding="utf-8") as stat_file:
            fields = stat_file.readline().split()
        if not fields or fields[0] != "cpu":
            raise RuntimeError("Unable to read aggregate CPU counters from /proc/stat")
        values = [int(value) for value in fields[1:]]
        idle = values[3] + (values[4] if len(values) > 4 else 0)
        return sum(values), idle

    first_total, first_idle = read_counters()
    time.sleep(sample_seconds)
    second_total, second_idle = read_counters()
    total_delta = second_total - first_total
    idle_delta = second_idle - first_idle
    if total_delta <= 0:
        raise RuntimeError("CPU counters did not advance; cannot calculate usage")
    return max(0.0, min(100.0, (1 - idle_delta / total_delta) * 100))


def memory_usage():
    """Return memory usage percentage using MemAvailable from /proc/meminfo."""
    values = {}
    with open("/proc/meminfo", "r", encoding="utf-8") as meminfo:
        for line in meminfo:
            key, value = line.split(":", 1)
            if key in ("MemTotal", "MemAvailable"):
                values[key] = int(value.strip().split()[0])
    total = values["MemTotal"]
    available = values["MemAvailable"]
    if total <= 0:
        raise RuntimeError("Invalid total memory reported by /proc/meminfo")
    return (total - available) / total * 100


def process_count():
    """Count visible Linux processes by numeric entries in /proc."""
    return sum(entry.name.isdigit() for entry in os.scandir("/proc"))


def main():
    parser = argparse.ArgumentParser(
        description="Check Linux CPU, memory, disk usage, and running process count."
    )
    parser.add_argument("--path", default="/", help="Filesystem path to check (default: /)")
    parser.add_argument("--cpu-threshold", type=float, default=80.0)
    parser.add_argument("--memory-threshold", type=float, default=80.0)
    parser.add_argument("--disk-threshold", type=float, default=80.0)
    parser.add_argument("--process-threshold", type=int, default=300)
    parser.add_argument("--sample-seconds", type=float, default=1.0)
    parser.add_argument("--log-file", default="system_health.log")
    args = parser.parse_args()

    for name in ("cpu_threshold", "memory_threshold", "disk_threshold"):
        if not 0 <= getattr(args, name) <= 100:
            parser.error(f"--{name.replace('_', '-')} must be between 0 and 100")
    if args.process_threshold < 1 or args.sample_seconds <= 0:
        parser.error("process threshold and sample interval must be greater than zero")

    configure_logging(args.log_file)
    try:
        cpu = cpu_usage(args.sample_seconds)
        memory = memory_usage()
        disk = shutil.disk_usage(args.path)
        disk_percent = disk.used / disk.total * 100
        processes = process_count()
    except (OSError, KeyError, RuntimeError, ValueError) as error:
        logging.exception("Unable to complete system health check: %s", error)
        return 2

    logging.info("Linux system health report")
    logging.info("CPU usage: %.2f%% (threshold: %.2f%%)", cpu, args.cpu_threshold)
    logging.info("Memory usage: %.2f%% (threshold: %.2f%%)", memory, args.memory_threshold)
    logging.info(
        "Disk usage on %s: %.2f%% (threshold: %.2f%%)",
        args.path, disk_percent, args.disk_threshold
    )
    logging.info(
        "Running processes: %d (threshold: %d)", processes, args.process_threshold
    )

    alerts = []
    if cpu > args.cpu_threshold:
        alerts.append(f"CPU usage is above threshold: {cpu:.2f}%")
    if memory > args.memory_threshold:
        alerts.append(f"Memory usage is above threshold: {memory:.2f}%")
    if disk_percent > args.disk_threshold:
        alerts.append(f"Disk usage on {args.path} is above threshold: {disk_percent:.2f}%")
    if processes > args.process_threshold:
        alerts.append(f"Process count is above threshold: {processes}")

    for alert in alerts:
        logging.warning("ALERT: %s", alert)
    if not alerts:
        logging.info("All monitored metrics are within configured thresholds.")

    return 1 if alerts else 0


if __name__ == "__main__":
    sys.exit(main())
