#!/usr/bin/env python3
#CS 310: Week 5 - Package Update Checker
# Harvey Walter
# created 9/29/2025

#!/usr/bin/env python3
import subprocess
from datetime import datetime

# Output file
output_file = "/var/tmp/update-list.txt"

def run_command(cmd):
    """Run a shell command and return output as text."""
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def main():
    # Update the package list
    subprocess.run("apt update -y", shell=True)

    # Get list of upgradable packages
    result = run_command("apt list --upgradable 2>/dev/null")

    # Add timestamp and save to file
    with open(output_file, "w") as f:
        f.write(f"Update Check Run: {datetime.now()}\n\n")
        f.write(result.stdout)

if __name__ == "__main__":
    main()