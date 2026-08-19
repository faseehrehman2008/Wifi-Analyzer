import subprocess
import re


def scan_wifi():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "networks", "mode=bssid"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        output = result.stdout

        networks = []
        current_ssid = ""
        current_auth = ""
        current_encryption = ""

        for line in output.splitlines():
            line = line.strip()

            if line.startswith("SSID ") and "BSSID" not in line:
                match = re.match(r"SSID \d+ : (.*)", line)

                if match:
                    current_ssid = match.group(1).strip()

            elif line.startswith("Authentication"):
                current_auth = line.split(":", 1)[1].strip()

            elif line.startswith("Encryption"):
                current_encryption = line.split(":", 1)[1].strip()

            elif line.startswith("BSSID"):
                bssid = line.split(":", 1)[1].strip()

                networks.append({
                    "ssid": current_ssid,
                    "bssid": bssid,
                    "authentication": current_auth,
                    "encryption": current_encryption,
                    "signal": "",
                    "channel": "",
                    "frequency": ""
                })

            elif line.startswith("Signal"):
                if networks:
                    networks[-1]["signal"] = line.split(":", 1)[1].strip()

            elif line.startswith("Channel"):
                if networks:
                    networks[-1]["channel"] = line.split(":", 1)[1].strip()

        return networks

    except Exception as error:
        print("Wi-Fi scan error:", error)
        return []