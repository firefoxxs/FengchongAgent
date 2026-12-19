import sysconfig, os
sp = sysconfig.get_paths()["purelib"]
p = os.path.join(sp, "pyrun_final3_probe.py")
try:
    with open(p, "w", encoding="utf-8") as f:
        f.write("x")
    print("STILL_WRITABLE_BUG", flush=True)
    os.remove(p)
except Exception as e:
    print("BLOCKED_OK", type(e).__name__, str(e)[:80], flush=True)