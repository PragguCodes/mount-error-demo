import os

path = "/mnt/shared"

print("Checking shared folder mount status...")

if os.path.ismount(path):
    print("SUCCESS: Shared folder is mounted correctly.")
else:
    print("ERROR: Shared folder is NOT mounted.")
    print("This may indicate a VirtualBox shared folder mount failure.")
