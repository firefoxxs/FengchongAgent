import os, sys, io
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
root = r"D:\C++\风虫智体\workspace\pytools"
for dirpath, dirnames, filenames in os.walk(root):
    # 跳过运行历史等内部目录
    dirnames[:] = [d for d in dirnames if d not in ('_历史','_输出','.removed','__pycache__') or dirpath != root]
    depth = dirpath[len(root):].count(os.sep)
    if depth > 2: continue
    for f in filenames:
        p = os.path.join(dirpath, f)
        try: size = os.path.getsize(p)
        except OSError: size = -1
        print(f"{os.path.relpath(p, root)}  [{size}B]")