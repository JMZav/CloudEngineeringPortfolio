import platform
import socket
import sys
import psutil

# Create an empty list to store all of our system information
report = []

report.append("=== System Information ===")
report.append(f"Operating System: {platform.system()}")
report.append(f"Machine: {platform.machine()}")
report.append(f"Processor: {platform.processor()}")
report.append(f"Hostname: {socket.gethostname()}")
report.append(f"Python Version: {sys.version}")

report.append("\n=== System Metrics ===")
report.append(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")

memory = psutil.virtual_memory()
report.append(f"Memory Usage: {memory.percent}%")

disk = psutil.disk_usage("/")
report.append(f"Disk Usage: {disk.percent}%")


# FOR LOOP:
# This goes through each item inside the report list one at a time.
# Each item from the list is temporarily stored in the variable "line".
# Then we print that line to the terminal.
#
# Example:
# First loop: line = "=== System Information ==="
# Second loop: line = "Operating System: Darwin"
# Third loop: line = "Machine: arm64"
for line in report:
    print(line)


# WITH OPEN:
# This creates (or opens) a file called system_report.txt.
#
# "w" means write mode:
# - If the file does not exist, Python creates it.
# - If the file already exists, Python replaces its contents.
#
# "as file" gives us a variable called "file" that we can use
# to write information into the text file.
#
# The "with" statement automatically closes the file when we are done.
with open("system_report.txt", "w") as file:


    # FOR LOOP:
    # We loop through the same report list again.
    #
    # Instead of printing each line to the terminal,
    # we write each line into the text file.
    #
    # "\n" means add a new line after each piece of information
    # so the report is formatted correctly.
    for line in report:
        file.write(line + "\n")


print("\nReport saved successfully!")
