import socket
infos = socket.getaddrinfo("pypi.org", 443, proto=socket.IPPROTO_TCP)
print("DNS_RESOLVED", sorted({a[4][0] for a in infos})[:3], flush=True)