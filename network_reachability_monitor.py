import subprocess
import threading
import csv
import platform
from datetime import datetime

param = "-n" if platform.system() == "Windows" else "-c"
# Below function is for ping checks 
def ping_device(device):
    ip = device["Device_ip"]
    result = subprocess.run(
    ["ping", param, "1", ip],
    capture_output=True,
    text=True,
    timeout=5
 )
    if result.returncode == 0:
        device["status"] = "UP"
    else:
        device["status"] = "DOWN"

inventory = [] # The empty list will accumulate the device details from your source file

try :

    with open(r"Inventory.csv", newline = "",encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            inventory.append(row)

except FileNotFoundError: 
    print("File not found"); exit()

    
if __name__ == "__main__":
    print("Devices loaded from inventory:\n")


    device_select  = input("Enter the site id: ").upper()

    site_device = []
    threads = []
    for device in inventory:
        if device["Site"].upper() == device_select:
            site_device.append(device)
    if not site_device:
        print("No Devices found for the site")
        exit()
    print(f"Devices found {len(site_device)}")
    print(" Checking device reachability........\n")
    print(f"\nDevices in site {device_select} :\n")


    for devices in site_device:
        thread = threading.Thread(target=ping_device, args=(devices,))
        thread.start()
        threads.append(thread)
    for thread in threads:
        thread.join()
    # This will print the device status on your terminal
    for device in site_device:
        # print(device)
        print(f"{device['Hostname']} → {device['Device_ip']} → {device['status']}")

        # print(f"{device["Hostname"]} = {device["Device_ip"]}")

    up = sum(1 for device in site_device if device["status"] == "UP")
    down = len(site_device) - up

    print("\n---------Summary---------")
    print(f"Total devices in site: {len(site_device)}")
    print(f"Reachable: {up}")
    print(f"Unreachable: {down}\n")

    # below code is  for report generation of the ping results

    report_generation = input("Would you like to generate the report ? y/n: ")
    if report_generation.lower() == "y":

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        report_name = f"report_{device_select}_{timestamp}.txt"
        with open(report_name, "w", encoding="utf-8") as report:

            report.write("NETWORK REACHABILITY REPORT\n")
            report.write("---------------------------------\n")
            report.write(f"Site: {device_select}\n")
            report.write(f"Generated: {timestamp}\n\n")

            report.write("Device Status:\n")
            report.write("---------------------------------\n")

            for device in site_device:
                report.write(f"{device['Hostname']} → {device['Device_ip']} → {device['status']}\n")

            report.write("\n----------- Summary -----------\n")
            report.write(f"Total devices: {len(site_device)}\n")
            report.write(f"Reachable: {up}\n")
            report.write(f"Unreachable: {down}")

        print(f"\nReport generated: {report_name}")

    else: 
        print("Report generation skipped. Closing the task.")
        

