import subprocess

# Start the first Python script in a screen session
screen_command1 = "screen -dmS BART python BART.py"
subprocess.run(screen_command1, shell=True)