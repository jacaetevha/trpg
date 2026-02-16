import sys
import re

# Function to strip ANSI color codes
def strip_ansi(text):
    ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    return ansi_escape.sub('', text)

# Read from stdin and strip colors
for line in sys.stdin:
    print(strip_ansi(line), end='')
