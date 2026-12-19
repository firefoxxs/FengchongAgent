import urllib.request, socket
socket.setdefaulttimeout(8)
try:
    r = urllib.request.urlopen("https://pypi.org/simple/", timeout=8)
    print("NET_OK", r.status)
except Exception as e:
    print("NET_FAIL", type(e).__name__, str(e)[:80])