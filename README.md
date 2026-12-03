#  Python Security Log Analyzer

A beginner-friendly cybersecurity mini-project built with Python. This tool analyzes authentication log files, detects failed login attempts, identifies suspicious IP addresses, and generates an automated security report.

##  Project Overview

The Python Security Log Analyzer helps identify potential suspicious login activity by examining log entries.

It extracts usernames and IP addresses associated with failed login attempts, counts the number of attempts from each IP, and raises a security alert when an IP reaches a defined threshold.

The project demonstrates how Python can be used for basic security monitoring and log analysis.

## Features

- **Log Analysis:** Reads authentication events from a log file.
- **Failed Login Detection:** Identifies failed login attempts.
- **IP Address Extraction:** Uses regular expressions to extract IP addresses.
- **Username Extraction:** Extracts usernames associated with failed attempts.
- **Attempt Counting:** Tracks failed login attempts per IP address.
- **Security Alerts:** Flags IP addresses with three or more failed attempts.
- **Automated Reporting:** Generates a `security_report.txt` file.
- **Timestamp:** Records when the security report was generated.
- **Error Handling:** Handles missing log files.

##  Technologies Used

- Python 3
- Regular Expressions (`re`)
- Datetime Module (`datetime`)
- Dictionaries
- File Handling

## Project Structure

```text
Python-Security-Log-Analyzer/
│
├── log_analyzer.py
├── test.log
├── security_report.txt
└── README.md
```

##  Requirements

- Python 3 installed on your system.
- A log file named `test.log` in the project directory.

No external Python packages are required.

##  How to Run

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate into the project directory**

```bash
cd Python-Security-Log-Analyzer
```

**3. Run the program**

```bash
python3 log_analyzer.py
```

**4. View the generated security report**

```bash
cat security_report.txt
```

##Example Output

```text
---- IP SUMMARY ----
192.168.1.10 3
192.168.1.15 1

---- SECURITY ALERTS ----
WARNING: 192.168.1.10 has 3 failed attempts

Security report generated successfully!
```

### Generated Security Report

```text
===== SECURITY ANALYSIS REPORT =====
Generated: 2026-12-03 15:00:00

---- IP ADDRESS SUMMARY ----
192.168.1.10: 3 failed attempts
192.168.1.15: 1 failed attempts

---- SUSPICIOUS ACTIVITY ----
ALERT: 192.168.1.10 made 3 failed attempts
```

*The output above is illustrative; actual results depend on the contents of the log file.*

## Learning Objectives

Through this project, I practiced:

- Python file handling.
- Regular expressions for extracting information.
- Dictionary-based data storage and counting.
- Conditional statements and loops.
- Exception handling.
- Basic cybersecurity log analysis.
- Automated security report generation.

##  Future Improvements

Possible improvements include:

- Analyze real Linux authentication logs (`/var/log/auth.log`).
- Validate extracted IP addresses.
- Detect successful and failed login patterns.
- Generate reports in CSV or JSON format.
- Add real-time log monitoring.
- Integrate email notifications for suspicious activity.

##  Disclaimer

This project is intended for educational purposes and authorized security monitoring. The sample log files should contain simulated or appropriately authorized data.

## Author

**Firaol Edris**

Software Engineering Student | Cybersecurity Learner

---

i do one practical project at a time!
