# Python Security Log Analyzer

## Overview

A beginner cybersecurity project built with Python to analyze security logs and identify suspicious failed login activity.

The analyzer reads login records, extracts usernames and timestamps, counts failed login attempts per user, and detects repeated failed logins within a two-minute time window.

## Features

- Reads security logs from a text file.
- Identifies failed login attempts.
- Extracts usernames and timestamps.
- Counts failed login attempts for each user.
- Sorts timestamps chronologically.
- Detects five or more failed login attempts within two minutes.
- Generates alerts for suspicious activity.

## Technologies Used

- Python 3
- Linux (Xubuntu)
- Datetime module

## Project Structure

```text
Project1/
├── analyzer.py
├── security.log
└── README.md
```

## How It Works

1. The program reads the security log file.
2. It identifies records containing `LOGIN_FAILED`.
3. It extracts the username and timestamp.
4. It stores timestamps separately for each user.
5. It counts failed login attempts.
6. It checks whether five or more attempts occurred within a two-minute window.
7. It displays an alert when the threshold is reached.

## Detection Rule

The analyzer generates an alert when a user has at least five failed login attempts within a two-minute window.

This is a suspicious-activity indicator, not proof of a successful attack.

## How to Run

1. Make sure Python 3 is installed.
2. Place `analyzer.py` and `security.log` in the same directory.
3. Open a terminal in that directory.
4. Run:

```bash
python3 analyzer.py
```

## Learning Outcomes

Through this project, I practised:

- Python dictionaries and lists.
- File handling.
- Loops and conditional statements.
- String manipulation.
- Timestamp parsing using datetime.
- Sliding time-window detection.
- Basic security log analysis.

## Disclaimer

This project is for educational and defensive cybersecurity purposes. The sample logs contain fictional data.