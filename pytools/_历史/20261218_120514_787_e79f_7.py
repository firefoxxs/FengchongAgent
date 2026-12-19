import os, time
t0 = time.monotonic()
def mark(s):
    print("%s +%.3fs" % (s, time.monotonic() - t0), flush=True)
mark("start")
try:
    data = open("paint_moon.py", "r", encoding="utf-8").readline()
    mark("READ_OK: " + data.strip()[:16])
except Exception as e:
    mark("READ_FAIL " + type(e).__name__ + " " + str(e)[:60])
try:
    os.makedirs("pyrun_mkdir_probe", exist_ok=True)
    mark("MKDIR_OK")
except Exception as e:
    mark("MKDIR_FAIL " + type(e).__name__ + " " + str(e)[:60])
mark("done")