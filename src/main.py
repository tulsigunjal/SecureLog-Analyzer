import argparse

from log_parser import parse_log_file
from detector import detect_brute_force
from report_generator import generate_report


def main():

    # Create command-line parser
    parser = argparse.ArgumentParser(
        description="SecureLog Analyzer - Brute-Force Detection Tool"
    )

    # Log file argument
    parser.add_argument(
        "--log",
        default="logs/security.log",
        help="Path to the security log file"
    )

    # Report file argument
    parser.add_argument(
        "--report",
        default="reports/security_report.csv",
        help="Path where the security report will be saved"
    )

    args = parser.parse_args()

    log_file = args.log
    report_file = args.report

    print("\n===================================")
    print("       SECURELOG ANALYZER")
    print("===================================")

    print(f"Analyzing log file: {log_file}")

    # Read and parse logs
    logs = parse_log_file(log_file)

    if not logs:
        print("\n❌ No valid security logs available.")
        return

    # Count failed login attempts
    failed_attempts = {}

    for log in logs:

        if log["action"] == "LOGIN FAILED":

            ip_address = log["ip_address"]

            if ip_address in failed_attempts:
                failed_attempts[ip_address] += 1
            else:
                failed_attempts[ip_address] = 1

    # Display failed login attempts
    print("\nFailed Login Attempts")
    print("=====================")

    for ip, count in failed_attempts.items():
        print(f"{ip} → {count}")

    # Detect brute-force activity
    suspicious_ips = detect_brute_force(logs)

    print("\nSecurity Assessment")
    print("===================")

    if suspicious_ips:

        for ip, details in suspicious_ips.items():

            print(f"🚨 IP Address: {ip}")
            print(f"Failed Attempts: {details['attempts']}")
            print(f"Risk Level: {details['risk']}")
            print(f"Threat: {details['threat']}")
            print("-------------------")

    else:

        print("✅ No suspicious activity detected.")

    # Generate report
    generate_report(suspicious_ips, report_file)


if __name__ == "__main__":
    main()