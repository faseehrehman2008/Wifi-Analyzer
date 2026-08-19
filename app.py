import tkinter as tk
from tkinter import ttk, messagebox

from config import APP_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT, COLUMNS
from scanner import scan_wifi


class WiFiAnalyzer:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(900, 500)

        self.create_ui()

    def create_ui(self):
        title = tk.Label(
            self.root,
            text="Wi-Fi Analyzer",
            font=("Segoe UI", 24, "bold")
        )
        title.pack(pady=(20, 5))

        subtitle = tk.Label(
            self.root,
            text="Nearby wireless networks and signal information",
            font=("Segoe UI", 11)
        )
        subtitle.pack(pady=(0, 15))

        controls = tk.Frame(self.root)
        controls.pack(fill="x", padx=20, pady=10)

        self.scan_button = tk.Button(
            controls,
            text="🔄 Scan Networks",
            font=("Segoe UI", 11, "bold"),
            padx=15,
            pady=7,
            command=self.scan
        )
        self.scan_button.pack(side="left")

        tk.Label(
            controls,
            text=" Search:",
            font=("Segoe UI", 11)
        ).pack(side="left", padx=(25, 5))

        self.search_var = tk.StringVar()

        self.search_entry = tk.Entry(
            controls,
            textvariable=self.search_var,
            font=("Segoe UI", 11),
            width=30
        )
        self.search_entry.pack(side="left")

        self.search_var.trace_add(
            "write",
            lambda *args: self.filter_networks()
        )

        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=COLUMNS,
            show="headings"
        )

        headings = {
            "SSID": "SSID",
            "Signal": "Signal",
            "Channel": "Channel",
            "Frequency": "Frequency",
            "Security": "Security",
            "BSSID": "BSSID"
        }

        widths = {
            "SSID": 200,
            "Signal": 120,
            "Channel": 100,
            "Frequency": 120,
            "Security": 180,
            "BSSID": 180
        }

        for column in COLUMNS:
            self.tree.heading(
                column,
                text=headings[column]
            )

            self.tree.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.status = tk.Label(
            self.root,
            text="Click 'Scan Networks' to start.",
            anchor="w",
            font=("Segoe UI", 10)
        )
        self.status.pack(
            fill="x",
            padx=20,
            pady=(5, 15)
        )

        self.networks = []

    def scan(self):
        self.status.config(text="Scanning Wi-Fi networks...")
        self.root.update_idletasks()

        self.networks = scan_wifi()

        self.display_networks(self.networks)

        self.status.config(
            text=f"Networks found: {len(self.networks)}"
        )

    def display_networks(self, networks):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for network in networks:
            security = network["authentication"]

            if network["encryption"]:
                security += f" / {network['encryption']}"

            self.tree.insert(
                "",
                "end",
                values=(
                    network["ssid"],
                    network["signal"],
                    network["channel"],
                    network["frequency"],
                    security,
                    network["bssid"]
                )
            )

    def filter_networks(self):
        search = self.search_var.get().lower()

        filtered = [
            network
            for network in self.networks
            if search in network["ssid"].lower()
        ]

        self.display_networks(filtered)


if __name__ == "__main__":
    root = tk.Tk()

    app = WiFiAnalyzer(root)

    root.mainloop()