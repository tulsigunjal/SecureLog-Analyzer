# 🔐 SecureLog Analyzer

A beginner-friendly Python cybersecurity tool that analyzes security logs and detects possible brute-force login attacks.

## 📌 Project Overview

SecureLog Analyzer is a command-line based cybersecurity project developed using Python.

The tool analyzes login security logs, identifies failed login attempts, validates IP addresses, checks failed attempts within a specific time window, and detects suspicious brute-force activity.

Detected threats are classified and exported into a CSV security report.

## 🎯 Objectives

- Analyze security login logs
- Identify failed login attempts
- Validate IP addresses
- Detect repeated login failures
- Analyze login attempts within a time window
- Identify possible brute-force attacks
- Generate a security report
- Handle invalid log entries safely

## 🚀 Features

- 📄 Security log parsing
- 🔍 Failed login detection
- 🌐 IPv4 address validation
- ⏱️ Time-window analysis
- 🚨 Brute-force attack detection
- ⚠️ Risk assessment
- 📊 CSV security report generation
- 🛡️ Error handling
- 🧪 Automated unit testing
- 💻 Command-line interface

## 🛠️ Technologies Used

- Python 3
- Python `argparse`
- Python `datetime`
- Python `ipaddress`
- Python `csv`
- Python `unittest`

No external Python packages are required.

## 📂 Project Structure

```text
SecureLog-Analyzer/
│
├── logs/
│   └── security.log
│
├── reports/
│   └── security_report.csv
│
├── src/
│   ├── main.py
│   ├── detector.py
│   ├── log_parser.py
│   └── report_generator.py
│
├── tests/
│   ├── test_detector.py
│   └── test_parser.py
│
├── .gitignore
└── README.md