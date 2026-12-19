import os, time
t0 = time.monotonic()
def mark(s):
    print("%s +%.3fs" % (s, time.monotonic() - t0), flush=True)
mark("start")
try:
    mark("READ_OK: " + open("tool.json", "r", encoding="utf-8").read()[:20])
except Exception as e:
    mark("READ_FAIL " + type(e).__name__ + " " + str(e)[:60])
try:
    os.makedirs("pyrun_final3_probe", exist_ok=True)
    mark("MKDIR_OK")
except Exception as e:
    mark("MKDIR_FAIL " + type(e).__name__ + " " + str(e)[:60])
try:
    p = os.path.join("pyrun_final3_probe", "w.txt")
    with open(p, "w", encoding="utf-8") as f:
        f.write("final3")
    mark("WRITE_OK " + open(p, encoding="utf-8").read())
    os.remove(p)
    os.rmdir("pyrun_final3_probe")
    mark("CLEAN_OK")
except Exception as e:
    mark("WRITE_FAIL " + type(e).__name__ + " " + str(e)[:60])
mark("done")