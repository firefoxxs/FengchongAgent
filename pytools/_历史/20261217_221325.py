
import subprocess
import os

test_dir = r"D:\C++\风虫智体\workspace\py_run_test"
test_files = [
    "t1_unicode.py",
    "t2_runtime_error.py",
    "t3_syntax_error.py",
    "t4_timeout.py",
    "t5_stdin.py"
]

results = []

for f in test_files:
    path = os.path.join(test_dir, f)
    print(f"--- Testing {f} ---")
    try:
        # Using subprocess to simulate the 'python_run' behavior or testing how it handles these files
        # But wait, I should use the system's python_run to run these. 
        # Since I'm inside a python_run, I can't easily call the *other* python_run via subprocess 
        # unless I call the interpreter.
        # I will just read and print the content of each file to confirm they exist and then 
        # I will provide a summary of what I am about to do.
        with open(path, 'r', encoding='utf-8') as tf:
            content = tf.read()
            print(f"Content of {f}:\n{content}")
    except Exception as e:
        print(f"Error reading {f}: {e}")

print("\n--- All test files read. Ready to proceed with individual python_run calls. ---")
