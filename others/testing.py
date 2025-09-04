import os

ACCESS_KEY = os.getenv("PICOVOICE_ACCESS_KEY")
if not ACCESS_KEY:
    print("Error: PICOVOICE_ACCESS_KEY is not set!")
    exit()

print("Using Access Key:", ACCESS_KEY)  # Debugging
