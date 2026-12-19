import os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
base = r"D:\C++\风虫智体\workspace\pytools"
print("=== ENV ===")
print("cwd:", os.getcwd())
print("exe:", sys.executable)
print("ver:", sys.version.split()[0])
print("platform:", sys.platform)
def show(rel, limit=6000):
    p = os.path.join(base, rel)
    print(f"\n===== {rel} =====")
    try:
        with open(p, 'r', encoding='utf-8', errors='replace') as f:
            t = f.read()
        print(t[:limit])
        if len(t) > limit: print(f"...[截断，共{len(t)}B]")
    except Exception as e:
        print("读取失败:", e)
show("_运行\\bootstrap.py")
show("python_run_review_report_v3.md")
show("python_run_review_report.md", 2500)