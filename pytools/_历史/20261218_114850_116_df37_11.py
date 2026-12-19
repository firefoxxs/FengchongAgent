import subprocess, sys
r = subprocess.run([sys.executable, "-c",
    "import urllib.request;print('CHILD_OK', urllib.request.urlopen('https://example.com', timeout=8).status)"],
    capture_output=True, text=True, timeout=25)
print("CHILD", r.returncode, r.stdout.strip(), r.stderr.strip()[:120], flush=True)