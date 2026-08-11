import ipaddress


def parse_log_file(log_file):

    logs = []

    try:

        with open(log_file, "r") as file:

            for line_number, line in enumerate(file, start=1):

                line = line.strip()

                # Skip empty lines
                if not line:
                    continue

                parts = line.split("|")

                # Check log format
                if len(parts) != 4:
                    print(
                        f"⚠️ Warning: Invalid log format "
                        f"at line {line_number}"
                    )
                    continue

                timestamp = parts[0].strip()
                ip_address = parts[1].strip()
                action = parts[2].strip()
                username = parts[3].strip()

                # Validate IPv4 address
                try:
                    ipaddress.ip_address(ip_address)

                except ValueError:
                    print(
                        f"⚠️ Warning: Invalid IP address "
                        f"at line {line_number}: {ip_address}"
                    )
                    continue

                log_data = {
                    "timestamp": timestamp,
                    "ip_address": ip_address,
                    "action": action,
                    "username": username
                }

                logs.append(log_data)

    except FileNotFoundError:

        print(f"❌ Error: Log file '{log_file}' not found.")

    except PermissionError:

        print(f"❌ Error: Permission denied for '{log_file}'.")

    return logs