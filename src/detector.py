from datetime import datetime


def detect_brute_force(logs, threshold=5, time_window=60):

    suspicious_ips = {}

    # Group failed login times by IP address
    failed_logins = {}

    for log in logs:

        if log["action"] == "LOGIN FAILED":

            ip_address = log["ip_address"]

            timestamp = datetime.strptime(
                log["timestamp"],
                "%Y-%m-%d %H:%M:%S"
            )

            if ip_address not in failed_logins:
                failed_logins[ip_address] = []

            failed_logins[ip_address].append(timestamp)

    # Check each IP address
    for ip_address, timestamps in failed_logins.items():

        timestamps.sort()

        for i in range(len(timestamps)):

            start_time = timestamps[i]

            count = 1

            for j in range(i + 1, len(timestamps)):

                difference = (
                    timestamps[j] - start_time
                ).total_seconds()

                if difference <= time_window:
                    count += 1
                else:
                    break

            if count >= threshold:

                suspicious_ips[ip_address] = {
                    "attempts": count,
                    "risk": "HIGH",
                    "threat": "Possible Brute-Force Attack"
                }

                break

    return suspicious_ips