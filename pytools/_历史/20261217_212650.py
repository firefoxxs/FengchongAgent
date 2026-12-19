import sys
import os

def test_large_output():
    print("--- Testing Large Output ---")
    # 生成约 100KB 的数据，超过 64KB 的阈值
    large_data = "A" * 1024 * 100 
    print(large_data)
    print("--- Large Output End ---")

def test_complex_error():
    print("\n--- Testing Complex Error ---")
    try:
        def nested_func():
            raise ValueError("Deep error inside nested function")
        nested_func()
    except Exception as e:
        print(f"Caught: {type(e).__name__}: {e}", file=sys.stderr)

def test_file_ops():
    print("\n--- Testing File Operations ---")
    test_file = "test_tool_integrity.tmp"
    with open(test_file, "w") as f:
        f.write("Integrity check content")
    
    if os.path.exists(test_file):
        with open(test_file, "r") as f:
            content = f.read()
        if content == "Integrity check content":
            print(f"File {test_file} verified.")
        os.remove(test_file)
        print(f"File {test_file} cleaned up.")
    else:
        print(f"File {test_file} NOT found!")

def test_env():
    print("\n--- Testing Environment Variables ---")
    val = os.environ.get("TEST_ENV_VAR", "NOT_SET")
    print(f"ENV_VAR value: {val}")

if __name__ == "__main__":
    test_large_output()
    test_complex_error()
    test_file_ops()
    test_env()
