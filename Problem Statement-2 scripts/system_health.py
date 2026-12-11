#!/usr/bin/env python3

# System Health Monitoring Script
# Checks CPU, memory, disk usage and running processes on Linux.

import os
import time
import shutil


# Read CPU information from Linux.
def get_cpu_usage():
    file = open("/proc/stat", "r")
    first_line = file.readline()
    file.close()

    values = first_line.split()
    idle_before = int(values[4])
    total_before = 0

    for value in values[1:]:
        total_before = total_before + int(value)

    time.sleep(1)

    file = open("/proc/stat", "r")
    second_line = file.readline()
    file.close()

    values = second_line.split()
    idle_after = int(values[4])
    total_after = 0

    for value in values[1:]:
        total_after = total_after + int(value)

    total_difference = total_after - total_before
    idle_difference = idle_after - idle_before

    if total_difference == 0:
        return 0

    cpu = (1 - idle_difference / total_difference) * 100
    return cpu


# Read memory information from Linux.
def get_memory_usage():
    file = open("/proc/meminfo", "r")
    lines = file.readlines()
    file.close()

    total_memory = 0
    available_memory = 0

    for line in lines:
        if line.startswith("MemTotal"):
            total_memory = int(line.split()[1])
        if line.startswith("MemAvailable"):
            available_memory = int(line.split()[1])

    used_memory = total_memory - available_memory
    memory_percent = (used_memory / total_memory) * 100
    return memory_percent


# Check disk usage of the root filesystem.
def get_disk_usage():
    disk = shutil.disk_usage("/")
    disk_percent = (disk.used / disk.total) * 100
    return disk_percent


# Count running processes using numbered folders in /proc.
def get_process_count():
    count = 0

    for item in os.listdir("/proc"):
        if item.isdigit():
            count = count + 1

    return count


# Print the result and save it in a log file.
def show_result(message):
    print(message)

    file = open("system_health.log", "a")
    file.write(message + "\n")
    file.close()


# Main program starts here.
cpu = get_cpu_usage()
memory = get_memory_usage()
disk = get_disk_usage()
processes = get_process_count()

show_result("System Health Report")
show_result("--------------------")
show_result("CPU Usage: " + str(round(cpu, 2)) + "%")
show_result("Memory Usage: " + str(round(memory, 2)) + "%")
show_result("Disk Usage: " + str(round(disk, 2)) + "%")
show_result("Running Processes: " + str(processes))

# Simple alert thresholds.
if cpu > 80:
    show_result("WARNING: CPU usage is above 80%")

if memory > 80:
    show_result("WARNING: Memory usage is above 80%")

if disk > 80:
    show_result("WARNING: Disk usage is above 80%")

if processes > 300:
    show_result("WARNING: Process count is above 300")

if cpu <= 80 and memory <= 80 and disk <= 80 and processes <= 300:
    show_result("All system values are within normal limits.")
