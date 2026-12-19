import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
data = sys.stdin.read()
print("GOT_STDIN:", repr(data))
print("STDIN_IS_TTY:", sys.stdin.isatty())