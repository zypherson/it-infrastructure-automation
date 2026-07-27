import os
import shutil

# Tell the script exactly where to look
source_dir = "UnsortedLogs"
compliant_dir = "Compliant_Archive"
non_compliant_dir = "Non_Compliant_Alerts"

print("Starting automated HIPAA infrastructure audit...")

# 1. Loop through every file in the unsorted directory
for filename in os.listdir(source_dir):
    if filename.endswith(".txt"):
        file_path = os.path.join(source_dir, filename)
        
        # 2. Open and read the text inside the log file
        with open(file_path, 'r') as file:
            content = file.read()
            
            # 3. Check if the security flag exists
            if "HIPAA-CONFIRMED" in content:
                print(f" -> {filename} passed compliance check. Archiving.")
                shutil.move(file_path, os.path.join(compliant_dir, filename))
            else:
                print(f" -> ALERT: {filename} failed compliance! Isolating.")
                shutil.move(file_path, os.path.join(non_compliant_dir, filename))

print("Audit processing routine complete.")


