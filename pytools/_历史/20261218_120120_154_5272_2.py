import os, tempfile
d = tempfile.gettempdir()
p = os.path.join(d, "pyrun_final_probe_temp_20261220.txt")
err = ""
try:
    with open(p, "w") as f:
        f.write("t\n")
    wrote = os.path.exists(p)
except Exception as e:
    wrote = False
    err = type(e).__name__ + ": " + str(e)[:120]
print("TEMP_DIR:", d)
print("WROTE:", wrote, flush=True)
if err:
    print("BLOCK_ERR:", err, flush=True)
if wrote:
    try:
        os.remove(p)
        print("CLEANUP_OK", flush=True)
    except Exception as e:
        print("CLEANUP_FAIL", repr(e), flush=True)