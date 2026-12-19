import sysconfig, os
sp = sysconfig.get_paths()["purelib"]
p = os.path.join(sp, "pyrun_final_probe_20261220.py")
err = ""
try:
    with open(p, "w", encoding="utf-8") as f:
        f.write("# probe\n")
    wrote = os.path.exists(p)
except Exception as e:
    wrote = False
    err = type(e).__name__ + ": " + str(e)[:120]
print("SITE_PACKAGES_SP:", sp)
print("WROTE:", wrote, flush=True)
if err:
    print("BLOCK_ERR:", err, flush=True)
if wrote:
    try:
        os.remove(p)
        print("CLEANUP_OK", flush=True)
    except Exception as e:
        print("CLEANUP_FAIL", repr(e), flush=True)