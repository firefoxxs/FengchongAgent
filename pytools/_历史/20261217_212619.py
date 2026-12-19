import sys

print("This is standard output")
print("This is standard error", file=sys.stderr)

try:
    print(1 / 0)
except ZeroDivisionError as e:
    print(f"Caught exception: {e}", file=sys.stderr)
