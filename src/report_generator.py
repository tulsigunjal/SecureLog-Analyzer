import csv


def generate_report(suspicious_ips, output_file):

    with open(output_file, "w", newline="") as file:

        writer = csv.writer(file)

        # CSV column headings
        writer.writerow([
            "IP Address",
            "Failed Attempts",
            "Risk Level",
            "Threat"
        ])

        # Write detected threats
        for ip, details in suspicious_ips.items():

            writer.writerow([
                ip,
                details["attempts"],
                details["risk"],
                details["threat"]
            ])

    print("\nSecurity report generated successfully.")
    print("Report:", output_file)