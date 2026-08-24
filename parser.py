import sys
import json

if len(sys.argv) < 2:
    print("Use: python3 parser.py <file_path>")
    sys.exit(1)

log_file = sys.argv[1]
counts = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            words = line.split()
            f = words.index("from")
            ip = words[f + 1]

            if ip in counts:
                counts[ip] += 1
            else:
                counts[ip] = 1
threshold = 2

print("\n--- [SECURE ALERT] ---")
for ip, count in counts.items():
    if count >= threshold:
        print(f"BRUTE-FORCE ATTACK DETECTED FROM IP: {ip} (Counts: {count})")

rd = {"threshold": threshold, "suspicious_ips": counts}

with open("report.json", "w") as outfile:
    json.dump(rd, outfile, indent=4)
print("\n[+] Success: Security report saved to report.json")