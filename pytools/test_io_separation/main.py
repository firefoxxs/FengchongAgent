import sys

print("--- Standard Output Start ---")
for i in range(5):
    print(f"Stdout line {i}")
print("--- Standard Output End ---")

print("--- Standard Error Start ---", file=sys.stderr)
print("This is a warning message.", file=sys.stderr)
print("This is an error message.", file=sys.stderr)
print("--- Standard Error End ---", file=sys.stderr)
