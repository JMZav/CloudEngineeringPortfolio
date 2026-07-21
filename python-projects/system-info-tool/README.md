# System Information Automation Tool

## Overview

This project is a Python automation script that collects system information and generates a system report.

The goal of this project was to practice Python scripting, system monitoring, and automation concepts that are commonly used in cloud engineering.

## Features

The script collects:

- Operating system information
- Machine architecture
- Processor information
- Hostname
- Python version
- CPU usage
- Memory usage
- Disk usage

The collected information is displayed in the terminal and saved to a report file.

## Technologies Used

- Python 3
- Git/GitHub
- psutil library

## Project Structure
system-info-tool/
│
├── system_info.py # Main Python automation script
├── system_report.txt # Generated system report
└── README.md # Project documentation


## How to Run

1. Clone the repository:


git clone <repository-url>


2. Navigate into the project folder:


cd system-info-tool


3. Install the required dependency:


pip3 install psutil


4. Run the script:


python3 system_info.py


## Example Output


=== System Information ===
Operating System: Darwin
Machine: arm64
Processor: arm

=== System Metrics ===
CPU Usage: 20%
Memory Usage: 60%
Disk Usage: 3%


## Future Improvements

Possible improvements:

- Add logging functionality
- Export reports as JSON
- Schedule automatic reports
- Upload reports to AWS S3
- Monitor remote servers
- Integrate with cloud monitoring tools