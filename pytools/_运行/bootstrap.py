
import os, sys, runpy, json, time, tempfile, threading
import socket  # noqa

script = os.environ.get("_PYTOOL_SCRIPT", "")
netlog = os.environ.get("_PYTOOL_NETLOG", "")
enforce_net = os.environ.get("_PYTOOL_NET_ENFORCE", "0") == "1"
allow_raw = os.environ.get("_PYTOOL_NET_ALLOW", "")
allow_net = [x.strip().lower() for x in allow_raw.split(",") if x.strip()]

workspace = os.environ.get("_PYTOOL_WORKSPACE", "")
deny_raw = os.environ.get("_PYTOOL_DENY_DIRS", "")
deny_dirs = [p for p in deny_raw.split("|") if p]

def _norm_path(p):
    try:
        if isinstance(p, int):
            return None
        if isinstance(p, bytes):
            p = os.fsdecode(p)
        p = os.fspath(p)
        if isinstance(p, bytes):
            p = os.fsdecode(p)
        return os.path.realpath(os.path.abspath(p))
    except Exception:
        return None

# ★ 所有路径根在安装 audit hook 之前全部预计算好，hook 内不再做任何惰性初始化
workspace_root = _norm_path(workspace) if workspace else ""
deny_roots = []
for d in [sys.prefix, getattr(sys, "base_prefix", "")] + deny_dirs:
    if d:
        r = _norm_path(d)
        if r and r not in deny_roots:
            deny_roots.append(r)
try:
    temp_root = _norm_path(tempfile.gettempdir()) or ""
except Exception:
    temp_root = ""

def _under(path, root):
    if not root:
        return False
    try:
        p = os.path.normcase(path)
        r = os.path.normcase(root)
        return p == r or p.startswith(r + os.sep)
    except Exception:
        return False

def _file_allowed(path, action):
    if not workspace_root:
        return True
    p = _norm_path(path)
    if not p:
        return True
    parts = [c.lower() for c in p.split(os.sep)]
    if "site-packages" in parts or "dist-packages" in parts:
        return False
    for r in deny_roots:
        if _under(p, r):
            return False
    if _under(p, workspace_root):
        return True
    if temp_root and _under(p, temp_root):
        return True
    return False

def _check_file(path, action):
    if not _file_allowed(path, action):
        raise PermissionError(
            "文件写白名单拒绝（仅允许 workspace/临时目录，禁止 site-packages 与内部敏感目录）: "
            + action + " " + str(path))

fd = None
if netlog:
    try:
        fd = os.open(netlog, os.O_WRONLY | os.O_CREAT | os.O_APPEND)
    except Exception:
        fd = None
seen = set()

def _host_of(addr):
    if isinstance(addr, tuple) and len(addr) >= 1:
        return str(addr[0])
    if isinstance(addr, bytes):
        return addr.decode("utf-8", "replace")
    if isinstance(addr, str):
        return addr
    return ""

def _allowed_net(host):
    h = host.lower()
    if not enforce_net:
        return True
    for a in allow_net:
        if a.startswith("*."):
            if h.endswith(a[1:]) or h == a[2:]:
                return True
        elif h == a:
            return True
    return False

def _record_net(host, ok):
    if host in seen:
        return
    seen.add(host)
    if fd is not None:
        try:
            line = json.dumps({"域名": host, "允许": ok, "时间": time.time()}, ensure_ascii=False)
            os.write(fd, (line + "\n").encode("utf-8"))
        except Exception:
            pass

def _is_write_open(mode, flags):
    try:
        if isinstance(mode, str) and any(ch in mode for ch in "wax+"):
            return True
        if isinstance(flags, int):
            wbits = getattr(os, "O_WRONLY", 1) | getattr(os, "O_RDWR", 2) | \
                getattr(os, "O_CREAT", 64) | getattr(os, "O_TRUNC", 512) | getattr(os, "O_APPEND", 1024)
            if flags & wbits:
                return True
    except Exception:
        pass
    return False

_guard = threading.local()

def _hook(event, args):
    # ★ 重入守卫：hook 内部产生的任何二级 audit 事件直接忽略
    if getattr(_guard, "busy", False):
        return
    _guard.busy = True
    try:
        # ---- 文件系统写白名单 ----
        if event == "open":
            if len(args) >= 3 and _is_write_open(args[1], args[2]):
                _check_file(args[0], "open")
            return
        if event in ("os.remove", "os.rmdir", "os.mkdir", "os.chmod", "os.chown", "os.truncate"):
            if args:
                _check_file(args[0], event)
            return
        if event in ("os.rename", "os.link", "os.symlink"):
            if len(args) >= 1:
                _check_file(args[0], event)
            if len(args) >= 2:
                _check_file(args[1], event)
            return

        # ---- 网络审计 ----
        host = ""
        if event in ("socket.getaddrinfo", "socket.gethostbyname", "socket.gethostbyaddr"):
            if args:
                host = _host_of(args[0])
        elif event == "socket.connect":
            if len(args) >= 2:
                host = _host_of(args[1])
        elif event == "socket.sendto":
            if len(args) >= 2:
                host = _host_of(args[1])
        if not host:
            return
        ok = _allowed_net(host)
        _record_net(host, ok)
        if not ok:
            raise PermissionError("网络策略禁止访问域名: " + host)
    finally:
        _guard.busy = False

sys.addaudithook(_hook)

if script:
    sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
    sys.argv = [script] + sys.argv[1:]
    prof = os.environ.get("_PYTOOL_PROFILE", "0") == "1"
    if prof:
        import cProfile, pstats
        pr = cProfile.Profile()
        pr.enable()
        try:
            runpy.run_path(script, run_name="__main__")
        finally:
            pr.disable()
            pstats.Stats(pr).sort_stats("cumtime").print_stats(25)
            sys.stdout.flush()
    else:
        runpy.run_path(script, run_name="__main__")
else:
    sys.exit(2)
