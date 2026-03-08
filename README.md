# Network Device Reachability Monitor

A **high-performance, multi-threaded Python utility** designed for **Network Engineers** to quickly audit device availability across specific sites using ICMP ping checks.

The tool reads device information from a CSV inventory, performs **parallel reachability checks**, and generates a **summary report** with optional timestamped export.

---

# Features

- **Multi-Threading**  
  Uses Python’s `threading` module to ping multiple devices simultaneously, greatly reducing execution time compared to sequential checks.

- **Cross-Platform Compatibility**  
  Automatically detects the host OS (Windows / Linux / macOS) and adjusts ICMP parameters accordingly.

- **Inventory-Driven Monitoring**  
  Reads device information directly from a CSV inventory file.

- **Case-Insensitive Site Search**  
  Handles variations in user input and CSV data (e.g., `hon`, `HON`, `Hon`).

- **Interactive Report Generation**  
  Optionally generates a timestamped `.txt` report containing device status and summary statistics.

- **Safe Execution**  
  Includes subprocess timeouts and error handling to prevent the script from hanging on unreachable devices.

---

# How It Works

1. **Data Ingestion**  
   Reads the device inventory from `Inventory.csv`.

2. **Filtering**  
   Filters devices based on a user-provided **Site ID**.

3. **Parallel Reachability Checks**  
   Spawns a thread for each device to perform ICMP ping checks simultaneously.

4. **Summary Generation**  
   Displays device status and reachability summary in the terminal.

5. **Optional Report Export**  
   Generates a timestamped report containing the results.

---

# CSV Configuration

The script requires an `Inventory.csv` file in the project root directory.

Required columns:

Device_ip, Hostname, Site, City, Country, Device_type

Example:

| Device_ip | Hostname | Site | City | Country | Device_type |
|-----------|----------|------|------|--------|-------------|
| 10.10.10.10 | HON_CS1 | HON | Honolulu | USA | Core Switch |
| 10.10.10.11 | HON_FW1 | HON | Honolulu | USA | Firewall |

---

# Project Structure

network-device-reachability-monitor
│
├── network_reachability_monitor.py
├── Inventory.csv
├── README.md

---

# Requirements

- Python 3.8+
- Git

No external Python libraries are required.

---

# Installation & Usage

### 1. Clone the repository

git clone https://github.com/PrateekTanwaralt/network-device-reachability-monitor.git

### 2. Navigate to the project directory

cd network-device-reachability-monitor

### 3. Run the script

python network_reachability_monitor.py

---

# Example Execution

Devices loaded from inventory:

Enter the site id: HON

Devices found 3  
Checking device reachability...

HON_CS1 → 10.10.10.10 → UP  
HON_FW1 → 10.10.10.11 → DOWN  
HON_SW2 → 10.10.10.12 → UP

---------Summary---------

Total devices in site: 3  
Reachable: 2  
Unreachable: 1  

Would you like to generate the report? y/n: y

Report generated: report_HON_2026-03-08_18-40-21.txt

---

# Sample Report Output

NETWORK REACHABILITY REPORT  
---------------------------------  
Site: HON  
Generated: 2026-03-08_18-40-21  

Device Status:  
---------------------------------  
HON_CS1 → 10.10.10.10 → UP  
HON_FW1 → 10.10.10.11 → DOWN  
HON_SW2 → 10.10.10.12 → UP  

----------- Summary -----------  
Total devices: 3  
Reachable: 2  
Unreachable: 1  

---

# Future Improvements

Planned enhancements:

- HTML report generation
- Logging support
- Thread pool optimization (`concurrent.futures`)
- Scheduled monitoring capability
- Network device SSH health checks

---

# Author

Prateek Tanwar

Network automation enthusiast focused on building practical tools for network monitoring and operations.
