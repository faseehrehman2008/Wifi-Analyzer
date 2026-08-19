import csv
from tkinter import filedialog, messagebox


def export_networks(networks):
    if not networks:
        messagebox.showwarning(
            "No Data",
            "There are no Wi-Fi networks to export."
        )
        return

    file_path = filedialog.asksaveasfilename(
        title="Export Wi-Fi Networks",
        defaultextension=".csv",
        filetypes=[
            ("CSV Files", "*.csv"),
            ("All Files", "*.*")
        ]
    )

    if not file_path:
        return

    try:
        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "SSID",
                "Signal",
                "Channel",
                "Frequency",
                "Security",
                "BSSID"
            ])

            for network in networks:
                security = network.get(
                    "authentication",
                    ""
                )

                encryption = network.get(
                    "encryption",
                    ""
                )

                if encryption:
                    security += f" / {encryption}"

                writer.writerow([
                    network.get("ssid", ""),
                    network.get("signal", ""),
                    network.get("channel", ""),
                    network.get("frequency", ""),
                    security,
                    network.get("bssid", "")
                ])

        messagebox.showinfo(
            "Export Complete",
            "Wi-Fi network information exported successfully."
        )

    except Exception as error:
        messagebox.showerror(
            "Export Error",
            f"Could not export data:\n{error}"
        )