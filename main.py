from scanner import scan_directory
import os

print("1. Run GUI")
print("2. Run Terminal Scan")

choice = input("Enter choice (1 or 2): ")

# ---------------- GUI MODE ----------------
if choice == "1":
    import gui   # this will open GUI automatically

# ---------------- TERMINAL MODE ----------------
elif choice == "2":
    path = input("Enter folder path to scan: ")

    if os.path.isdir(path):

        # Dummy functions for terminal
        def log(msg):
            print(msg)

        def progress(p):
            print(f"Progress: {p}%")

        def suspicious(msg):
            print("SUSPICIOUS:", msg)

        def timeline(msg):
            pass  # optional

        scan_directory(path, "CLI_CASE", "CLI_USER",
                       log, progress, suspicious, timeline)
    else:
        print("Please enter a valid folder path!")

else:
    print("Invalid choice")