import urllib.request, socket
socket.setdefaulttimeout(8)
r = urllib.request.urlopen("https://pypi.org/simple/", timeout=8)
print("NET", r.status)