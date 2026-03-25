import os
import time

# Suspicious file extensions
suspicious_extensions = [".exe", ".bat", ".ps1", ".dll"]

# Artifact file extensions
document_extensions = [".pdf", ".docx", ".txt", ".xlsx"]
image_extensions = [".jpg", ".jpeg", ".png"]
archive_extensions = [".zip", ".rar"]
log_extensions = [".log"]


def scan_directory(path, case_id, investigator,
                   log_func, progress_func, suspicious_func, timeline_func):

    log_func("🔍 Scanning started...\n")

    suspicious_count = 0
    timeline = []

    total_files = sum(len(files) for _, _, files in os.walk(path))
    count = 0

    with open("forensic_report.txt", "w", encoding="utf-8") as report:

        report.write("Cyber Forensic Investigation Report\n\n")
        report.write("Case ID: " + case_id + "\n")
        report.write("Investigator: " + investigator + "\n")
        report.write("Scan Date: " + time.ctime() + "\n\n")

        for root, dirs, files in os.walk(path):
            for file in files:

                full_path = os.path.join(root, file)

                try:
                    size = os.path.getsize(full_path)
                    created = time.ctime(os.path.getctime(full_path))
                    modified = time.ctime(os.path.getmtime(full_path))

                    # Timeline
                    timeline.append((created, file + " created"))
                    timeline.append((modified, file + " modified"))

                    # Logs
                    log_func("📁 File: " + file)
                    log_func("📍 Location: " + full_path)

                    report.write("File: " + file + "\n")
                    report.write("Location: " + full_path + "\n")
                    report.write("Size: " + str(size) + " bytes\n")
                    report.write("Created: " + created + "\n")
                    report.write("Modified: " + modified + "\n")

                    # Suspicious detection
                    if file.lower().endswith(tuple(suspicious_extensions)):
                        suspicious_func("⚠ " + file + " → " + full_path)
                        report.write("⚠ Suspicious File Detected\n")
                        suspicious_count += 1

                    # Artifact logs (only in Logs tab)
                    if file.lower().endswith(tuple(document_extensions)):
                        log_func("📄 Document Found: " + file)

                    if file.lower().endswith(tuple(image_extensions)):
                        log_func("🖼 Image Found: " + file)

                    if file.lower().endswith(tuple(archive_extensions)):
                        log_func("📦 Archive Found: " + file)

                    if file.lower().endswith(tuple(log_extensions)):
                        log_func("📜 Log File Found: " + file)

                    report.write("\n-----------------------------\n")

                    # Send timeline to GUI
                    timeline_func(created + " - Created - " + file)
                    timeline_func(modified + " - Modified - " + file)

                except Exception as e:
                    log_func("Error: " + str(e))

                # Progress update
                count += 1
                percent = int((count / total_files) * 100) if total_files > 0 else 0
                progress_func(percent)

        report.write("\nTotal Suspicious Files Found: " + str(suspicious_count) + "\n")

        report.write("\n--- Investigation Timeline ---\n")
        for event in timeline:
            report.write(event[0] + " - " + event[1] + "\n")

    log_func("\n✅ Scan Completed!")