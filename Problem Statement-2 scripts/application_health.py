#!/usr/bin/env python3

# Application Health Checker
# Checks whether a website is responding.

import sys
import time
from urllib.request import urlopen
from urllib.error import HTTPError, URLError


# Get the website URL from the command line.
if len(sys.argv) < 2:
    print("Usage: python3 application_health.py https://example.com")
    sys.exit(1)

url = sys.argv[1]

# Start measuring response time.
start_time = time.time()

try:
    # Open the website and get its response.
    response = urlopen(url, timeout=5)
    status_code = response.getcode()
    response.close()

    end_time = time.time()
    response_time = end_time - start_time

    if status_code == 200:
        result = "UP"
        message = "Website is working correctly."
    else:
        result = "DOWN"
        message = "Website returned an unexpected status."

except HTTPError as error:
    # Website responded, but returned an HTTP error.
    status_code = error.code
    end_time = time.time()
    response_time = end_time - start_time
    result = "DOWN"
    message = "Website returned an HTTP error."

except URLError as error:
    # Website could not be reached.
    status_code = "No response"
    end_time = time.time()
    response_time = end_time - start_time
    result = "DOWN"
    message = "Could not connect to the website: " + str(error.reason)

except Exception as error:
    # Handle any other unexpected error.
    status_code = "Unknown"
    end_time = time.time()
    response_time = end_time - start_time
    result = "DOWN"
    message = "Error: " + str(error)


# Display the result.
output = result + ": " + url
output = output + " | HTTP " + str(status_code)
output = output + " | Response time: " + str(round(response_time, 3)) + " seconds"
output = output + " | " + message

print(output)

# Save the result in a log file.
file = open("application_health.log", "a")
file.write(output + "\n")
file.close()

# Return success or failure status.
if result == "UP":
    sys.exit(0)
else:
    sys.exit(1)
