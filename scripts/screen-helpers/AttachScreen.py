import subprocess
import sys

# Check if a session name is provided as a command-line argument
if len(sys.argv) != 2:
    print("Usage: python attach_screen.py <session_name>")
    sys.exit(1)

# Get the session name from the command-line argument
session_name = sys.argv[1]

# Attach to the specified screen session
attach_command = f"screen -r {session_name}"
subprocess.run(attach_command, shell=True)
