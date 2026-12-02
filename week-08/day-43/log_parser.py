
from pathlib import Path
from collections import Counter
import re

# Input and output paths
LOG_FILE = Path("application.log")
REPORT_DIR = Path("reports")

# Recognized log levels
LOG_LEVELS = [
    "DEBUG",
    "INFO",
    "WARNING",
    "ERROR",
    "CRITICAL"
]


def parse_logs():
    # Check whether the log file exists
    if not LOG_FILE.exists():
        print(f"Log file not found: {LOG_FILE.resolve()}")
        return

    # Create reports folder
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # Store log entries
    errors = []
    warnings = []
    counts = Counter()

    # Match a log level as a separate word
    pattern = re.compile(
        r"\b(DEBUG|INFO|WARNING|ERROR|CRITICAL)\b"
    )

    # Read the log file
    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            match = pattern.search(line)

            if not match:
                continue

            level = match.group(1)

            # Count log levels
            counts[level] += 1

            # Extract errors and warnings
            if level == "ERROR" or level == "CRITICAL":
                errors.append(line)

            elif level == "WARNING":
                warnings.append(line)

    # Save errors
    (REPORT_DIR / "errors.txt").write_text(
        "\n".join(errors),
        encoding="utf-8"
    )

    # Save warnings
    (REPORT_DIR / "warnings.txt").write_text(
        "\n".join(warnings),
        encoding="utf-8"
    )

    # Generate summary
    total_entries = sum(counts.values())

    summary = [
        "========== LOG SUMMARY ==========",
        f"Total log entries: {total_entries}",
        ""
    ]

    for level in LOG_LEVELS:
        summary.append(f"{level}: {counts[level]}")

    summary.extend([
        "",
        f"Total errors and critical events: {len(errors)}",
        f"Total warnings: {len(warnings)}"
    ])

    summary_text = "\n".join(summary)

    # Save summary
    (REPORT_DIR / "summary.txt").write_text(
        summary_text,
        encoding="utf-8"
    )

    # Display summary
    print(summary_text)
    print("\nReports saved successfully!")
    print(f"Report folder: {REPORT_DIR.resolve()}")


if __name__ == "__main__":
    parse_logs()
