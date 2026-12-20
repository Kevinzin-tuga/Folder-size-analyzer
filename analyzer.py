import os
import sys
import tkinter as tk
from tkinter import filedialog, ttk


def get_folder_size(path):
    total = 0
    try:
        for entry in os.scandir(path):
            if entry.is_file(follow_symlinks=False):
                total += entry.stat().st_size
            elif entry.is_dir(follow_symlinks=False):
                total += get_folder_size(entry.path)
    except (PermissionError, FileNotFoundError, OSError):
        pass
    return total


def format_size(size_bytes):
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} PB"


class FolderSizeApp:
    def __init__(self, root, initial_path):
        self.root = root
        self.root.title("Folder Size Analyzer")
        self.root.geometry("680x500")
        self.root.configure(bg="#1e1e1e")

        header = tk.Frame(root, bg="#1e1e1e")
        header.pack(fill="x", padx=16, pady=12)

        self.path_label = tk.Label(
            header,
            text=f"Folder: {initial_path}",
            fg="#ffffff",
            bg="#1e1e1e",
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )
        self.path_label.pack(side="left", fill="x", expand=True)

        choose_btn = tk.Button(
            header,
            text="Choose Folder",
            command=self.pick_folder,
            bg="#0078d4",
            fg="#ffffff",
            relief="flat",
            padx=12,
            pady=4,
            cursor="hand2",
        )
        choose_btn.pack(side="right")

        container = tk.Frame(root, bg="#1e1e1e")
        container.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        self.canvas = tk.Canvas(container, bg="#1e1e1e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.list_frame = tk.Frame(self.canvas, bg="#1e1e1e")

        self.list_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")),
        )
        self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self.load_folder(initial_path)

    def _on_mousewheel(self, event):
        if self.canvas.winfo_exists():
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def pick_folder(self):
        selected = filedialog.askdirectory()
        if selected:
            self.load_folder(selected)

    def load_folder(self, target):
        self.path_label.config(text=f"Folder: {os.path.abspath(target)}")
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        sizes = []
        try:
            for entry in os.scandir(target):
                if entry.is_dir(follow_symlinks=False):
                    sizes.append((entry.name, get_folder_size(entry.path)))
        except PermissionError:
            tk.Label(
                self.list_frame,
                text="Without permission to read this folder.",
                fg="#ff6b6b",
                bg="#1e1e1e",
            ).pack(anchor="w", pady=8)
            return

        sizes.sort(key=lambda x: x[1], reverse=True)
        total_size = sum(size for _, size in sizes)

        if not sizes:
            tk.Label(
                self.list_frame,
                text="There are no subfolders here.",
                fg="#cccccc",
                bg="#1e1e1e",
            ).pack(anchor="w", pady=8)
            return

        for name, size in sizes:
            ratio = (size / total_size) if total_size > 0 else 0.0
            pct = int(round(ratio * 100))

            row = tk.Frame(self.list_frame, bg="#2b2b2b", pady=8, padx=10)
            row.pack(fill="x", pady=4, ipadx=4)

            info = tk.Label(
                row,
                text=f"{name} ({format_size(size)})",
                fg="#ffffff",
                bg="#2b2b2b",
                font=("Segoe UI", 9, "bold"),
                anchor="w",
                width=34,
            )
            info.pack(side="left")

            bar_bg = tk.Canvas(
                row,
                width=220,
                height=18,
                bg="#e6e6e6",
                highlightthickness=1,
                highlightbackground="#888888",
            )
            bar_bg.pack(side="left", padx=10)
            fill_width = int(220 * ratio)
            if fill_width > 0:
                bar_bg.create_rectangle(0, 0, fill_width, 18, fill="#0078d4", width=0)

            pct_label = tk.Label(
                row,
                text=f"{pct}%",
                fg="#ffffff",
                bg="#2b2b2b",
                font=("Segoe UI", 9, "bold"),
                width=5,
                anchor="e",
            )
            pct_label.pack(side="left")


if __name__ == "__main__":
    start_path = (
        sys.argv[1] if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.getcwd()
    )
    root = tk.Tk()
    app = FolderSizeApp(root, start_path)
    root.mainloop()
