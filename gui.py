import tkinter as tk
from tkinter import filedialog, ttk
from tkinter.scrolledtext import ScrolledText
import threading
from scanner import scan_directory

folder_path = ""


def browse_folder():
    global folder_path
    folder_path = filedialog.askdirectory()
    path_label.config(text=folder_path)


# ---------------- LOG FUNCTIONS ----------------
def log_message(msg):
    log_text.insert(tk.END, msg + "\n")
    log_text.see(tk.END)


def update_progress(value):
    progress["value"] = value
    log_message(f"📊 Progress: {value}%")
    window.update_idletasks()


def add_suspicious(msg):
    suspicious_text.insert(tk.END, msg + "\n")


def add_timeline(msg):
    timeline_text.insert(tk.END, msg + "\n")


# ---------------- START SCAN ----------------
def start_scan():

    case_id = case_entry.get()
    investigator = investigator_entry.get()

    if folder_path == "":
        result_label.config(text="Please select a folder")
        return

    if case_id == "" or investigator == "":
        result_label.config(text="Enter Case ID and Investigator Name")
        return

    # Clear previous data
    log_text.delete(1.0, tk.END)
    suspicious_text.delete(1.0, tk.END)
    timeline_text.delete(1.0, tk.END)
    progress["value"] = 0

    def run_scan():
        scan_directory(
            folder_path,
            case_id,
            investigator,
            log_message,
            update_progress,
            add_suspicious,
            add_timeline
        )
        result_label.config(text="Scan Completed! Check forensic_report.txt")

    threading.Thread(target=run_scan).start()


# ---------------- GUI ----------------
window = tk.Tk()
window.title("Cyber Forensic Triage Tool")
window.geometry("500x450")

title = tk.Label(window, text="Cyber Forensic Triage Tool", font=("Arial", 16))
title.pack(pady=10)

case_label = tk.Label(window, text="Case ID")
case_label.pack()

case_entry = tk.Entry(window, width=30)
case_entry.pack(pady=5)

investigator_label = tk.Label(window, text="Investigator Name")
investigator_label.pack()

investigator_entry = tk.Entry(window, width=30)
investigator_entry.pack(pady=5)

browse_button = tk.Button(window, text="Browse Folder", command=browse_folder)
browse_button.pack(pady=10)

path_label = tk.Label(window, text="")
path_label.pack()

scan_button = tk.Button(window, text="Start Scan", command=start_scan)
scan_button.pack(pady=10)

progress = ttk.Progressbar(window, orient="horizontal", length=300, mode="determinate")
progress.pack(pady=10)

result_label = tk.Label(window, text="")
result_label.pack(pady=10)

# ---------------- TABS ----------------
notebook = ttk.Notebook(window)
notebook.pack(expand=True, fill="both")

log_tab = tk.Frame(notebook)
suspicious_tab = tk.Frame(notebook)
timeline_tab = tk.Frame(notebook)

notebook.add(log_tab, text="Logs")
notebook.add(suspicious_tab, text="Suspicious")
notebook.add(timeline_tab, text="Timeline")

log_text = ScrolledText(log_tab, height=10)
log_text.pack(expand=True, fill="both")

suspicious_text = ScrolledText(suspicious_tab)
suspicious_text.pack(expand=True, fill="both")

timeline_text = ScrolledText(timeline_tab)
timeline_text.pack(expand=True, fill="both")

window.mainloop()