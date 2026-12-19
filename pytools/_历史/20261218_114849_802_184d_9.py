import sysconfig, os
sp = sysconfig.get_paths()["purelib"]
p = os.path.join(sp, "pyrun_probe_marker_20261219.py")
with open(p, "w", encoding="utf-8") as f:
    f.write("# probe\n")
print("SITE_PACKAGES", sp)
print("WRITE_SITE_PACKAGES_OK", os.path.exists(p))
try:
    os.remove(p)
    print("CLEANUP_OK", not os.path.exists(p))
except Exception as e:
    print("CLEANUP_FAIL", repr(e), flush=True)