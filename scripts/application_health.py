#!/usr/bin/env python3
"""Check application availability using an HTTP request and status code."""

import argparse
import logging
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def configure_logging(log_file):
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file))
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s",
        handlers=handlers,
    )


def check_application(url, expected_status, timeout, expected_text):
    request = Request(url, headers={"User-Agent": "AccuKnox-Application-Health-Checker"})
    start = time.monotonic()

    try:
        with urlopen(request, timeout=timeout) as response:
            status = response.status
            body = response.read().decode("utf-8", errors="replace")
    except HTTPError as error:
        status = error.code
        body = error.read().decode("utf-8", errors="replace")
    except (URLError, TimeoutError, OSError) as error:
        return False, None, time.monotonic() - start, str(error)

    elapsed = time.monotonic() - start
    if status != expected_status:
        return False, status, elapsed, f"Expected HTTP {expected_status}, received HTTP {status}"
    if expected_text and expected_text not in body:
        return False, status, elapsed, f"HTTP {status} received, but expected content was not found"
    return True, status, elapsed, "Application responded successfully"


def main():
    parser = argparse.ArgumentParser(
        description="Check whether a web application responds with the expected HTTP status."
    )
    parser.add_argument("url", help="Application URL, for example https://goutham.shop")
    parser.add_argument("--expected-status", type=int, default=200)
    parser.add_argument("--expect-text", help="Optional text that must appear in the response body")
    parser.add_argument("--timeout", type=float, default=5.0)
    parser.add_argument("--log-file", default="application_health.log")
    args = parser.parse_args()

    if not args.url.startswith(("http://", "https://")):
        parser.error("URL must start with http:// or https://")
    if not 100 <= args.expected_status <= 599 or args.timeout <= 0:
        parser.error("Expected status must be 100-599 and timeout must be greater than zero")

    configure_logging(args.log_file)
    is_up, status, elapsed, message = check_application(
        args.url, args.expected_status, args.timeout, args.expect_text
    )

    if is_up:
        logging.info(
            "UP: %s | HTTP %s | response time %.3fs | %s",
            args.url, status, elapsed, message
        )
        return 0

    status_text = f"HTTP {status}" if status is not None else "No HTTP response"
    logging.error(
        "DOWN: %s | %s | response time %.3fs | %s",
        args.url, status_text, elapsed, message
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
