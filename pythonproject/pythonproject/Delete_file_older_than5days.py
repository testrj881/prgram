import os
import time

# Configuration
folder_path = "/path/to/your/folder"  # Replace with your directory path
days_threshold = 5  # Files older than this will be deleted

# Convert days to seconds
now = time.time()
cutoff = now - (days_threshold * 86400)  # 86400 seconds in a day

# Walk through all files in the folder
for root, dirs, files in os.walk(folder_path):
    for file_name in files:
        file_path = os.path.join(root, file_name)
        file_modified_time = os.path.getmtime(file_path)

        if file_modified_time < cutoff:
            try:
                os.remove(file_path)
                print(f"Deleted: {file_path}")
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")
