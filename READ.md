# Log Parser & Brute-Force Detector 

A Python script for analyzing SSH authentication logs to detect IP addresses with repeated failed login attempts.

The script parses log files, extracts source IPs associated with `Failed password` events, counts attempt frequency, and flags addresses that reach a defined security threshold. Results are also exported to a structured JSON report.

## Features

- **SSH Log Parsing** — Detects `Failed password` authentication events.
- **IP Extraction** — Extracts the source IP address from each failed login attempt.
- **Attempt Counting** — Tracks failed authentication attempts per IP using Python dictionaries.
- **Brute-Force Detection** — Flags IPs that reach the defined attempt threshold.
- **JSON Reporting** — Saves the analysis results to `report.json`.
- **Command-Line Input** — Accepts the log file path via `sys.argv`.

## Usage

Run the script by providing the path to an SSH authentication log file:

```bash
python3 parser.py server.log
```

## Example Console Output

```text
--- [SECURE ALERT] ---
BRUTE-FORCE ATTACK DETECTED FROM IP: 45.33.32.156 (Counts: 3)

[+] Success: Security report saved to report.json
```

### Generated `report.json`

```json
{
    "threshold": 2,
    "suspicious_ips": {
        "45.33.32.156": 3,
        "185.220.101.5": 1
    }
}
```

## How It Works

1. Reads the specified log file line by line.
2. Searches for `Failed password` events.
3. Extracts the source IP address following the `from` keyword.
4. Counts failed login attempts for each unique IP.
5. Compares the counts against the defined security threshold.
6. Exports the results to `report.json`.

## Use Case

Built as a hands-on SOC log analysis project to practice processing authentication events and implementing basic brute-force detection logic in Python.

It can be used as a lightweight log triage tool or as a starting point for building more advanced detection rules.

## Limitations

This is a simplified log parser and should not be used as a standalone prevention system.

Current limitations include:

- Detection is based only on the total number of failed attempts per IP.
- No time-window tracking is implemented (for example, 5 failures in 1 minute vs. 5 failures over 24 hours).
- Failed logins are not correlated with subsequent successful logins.
- Distributed brute-force attacks across multiple IP addresses are not detected.
- No IP reputation or threat-intelligence lookups are performed.

## Future Improvements

- Add configurable thresholds through command-line arguments.
- Add time-based detection windows.
- Handle malformed or unexpected log entries.
- Add unit tests.
- Support additional authentication log formats.
- Add optional IP reputation lookups.
