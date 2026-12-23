"""PLG 插件框架（PLG-001/002/003/004 参考实现）。

职责（与 插件注册中心 解耦，纯文件+脚本可独立运行与验收）：
  1. manifest 校验（PLG-001）：必填字段/类型缺失即拒绝加载并说明原因
  2. 生命周期（PLG-002）：load → enable → disable → unload 四态，状态持久化到 .生命周期状态.json
  3. 失败隔离（PLG-003）：以独立子进程执行插件操作，崩溃/超时只影响本次调用
  4. 依赖自动补装（PLG-004）：逐依赖 import 探测，缺失自动 pip install

用法：
  python plg框架.py validate  <插件目录>
  python plg框架.py lifecycle <插件目录> load|enable|disable|unload|状态
  python plg框架.py invoke    <插件目录> <op> [--name X] [--sec N] [--timeout N]
  python plg框架.py selftest  <插件目录>      # 一键全链路自检（正例/崩溃/超时/禁用）

退出码：0 成功；2 校验失败；3 生命周期非法；4 调用失败；5 超时
输出：统一单行 JSON（ensure_ascii=False）；selftest 为缩进 JSON
"""
import json
import os
import subprocess
import sys
import time

REQUIRED_FIELDS = {
    "id": str, "名称": str, "版本": str, "依赖": list,
    "命令": list, "启用": bool, "超时秒": int,
}
VALID_TRANSITIONS = {
    "未加载": {"load"},
    "已加载": {"enable", "unload"},
    "已启用": {"disable", "unload"},
    "已禁用": {"enable", "unload"},
}
EXIT = {"ok": 0, "invalid": 2, "illegal": 3, "call_failed": 4, "timeout": 5}


def _fail(code, msg, **extra):
    payload = {"ok": False, "error": msg, "code": code}
    payload.update(extra)
    print(json.dumps(payload, ensure_ascii=False))
    sys.exit(EXIT[code])


def _out(payload):
    print(json.dumps({"ok": True, **payload}, ensure_ascii=False))
    sys.exit(EXIT["ok"])


def _load_json(path, default):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8-sig") as f:
        return json.load(f)


def _here():
    return os.path.dirname(os.path.abspath(__file__))


def _find_venv():
    """共享 venv 优先，缺位退化系统解释器。"""
    here = _here()
    for cand in (
        os.path.join(os.path.dirname(here), "plugins", ".venv", "Scripts"),
        os.path.join(here, ".venv", "Scripts"),
        os.path.join(here, "..", "plugins", ".venv", "Scripts"),
    ):
        if os.path.exists(os.path.join(cand, "python.exe")):
            return os.path.join(cand, "python.exe"), cand
    return sys.executable, os.path.dirname(sys.executable)


PY, VENV_DIR = _find_venv()


def _state_path():
    return os.path.join(_here(), ".生命周期状态.json")


def _read_state():
    return _load_json(_state_path(), {})


def _write_state(state):
    with open(_state_path(), "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def _manifest(plugin_dir):
    mf = _load_json(os.path.join(plugin_dir, "plugin.json"), None)
    if mf is None:
        _fail("invalid", f"manifest 缺失或不可读：{os.path.join(plugin_dir, 'plugin.json')}")
    return mf


# ---------------------------------------------------------------- PLG-001
def cmd_validate(plugin_dir):
    mf_path = os.path.join(plugin_dir, "plugin.json")
    if not os.path.exists(mf_path):
        _fail("invalid", f"manifest 缺失：{mf_path}")
    try:
        with open(mf_path, encoding="utf-8-sig") as f:
            mf = json.load(f)
    except json.JSONDecodeError as e:
        _fail("invalid", f"manifest JSON 非法：{e}")
    problems = []
    for field, typ in REQUIRED_FIELDS.items():
        if field not in mf:
            problems.append(f"缺必填字段 [{field}]")
        elif not isinstance(mf[field], typ):
            problems.append(f"字段 [{field}] 应为 {typ.__name__}，实为 {type(mf[field]).__name__}")
    if problems:
        _fail("invalid", "；".join(problems))
    _out({"action": "validate", "plugin": mf["id"], "版本": mf["版本"],
          "message": "manifest 校验通过"})


# ---------------------------------------------------------------- PLG-002
def cmd_lifecycle(plugin_dir, action):
    mf = _manifest(plugin_dir)
    pid = mf.get("id", os.path.basename(os.path.abspath(plugin_dir)))
    state = _read_state()
    cur = state.get(pid, {}).get("状态", "未加载")
    if action == "状态":
        _out({"action": "状态", "plugin": pid, "状态": cur})
    if action not in VALID_TRANSITIONS.get(cur, set()):
        _fail("illegal", f"非法状态迁移：{cur} → {action}", plugin=pid, 当前状态=cur)
    new_state = {"load": "已加载", "enable": "已启用",
                 "disable": "已禁用", "unload": "未加载"}[action]
    entry = state.get(pid, {})
    entry.update({"状态": new_state, "更新时间": time.strftime("%Y-%m-%d %H:%M:%S")})
    if action == "enable":
        entry["启用次数"] = entry.get("启用次数", 0) + 1
    state[pid] = entry
    _write_state(state)
    _out({"action": action, "plugin": pid, "状态迁移": f"{cur} → {new_state}"})


# ---------------------------------------------------------------- PLG-005
def _hash_tree(root, skip=("versions",)):
    """插件目录内容指纹：相对路径+字节内容的组合 sha256（前 16 位）。"""
    import hashlib
    h = hashlib.sha256()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for fn in sorted(filenames):
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, root).replace("\\", "/")
            h.update(rel.encode("utf-8"))
            with open(fp, "rb") as f:
                h.update(f.read())
    return h.hexdigest()[:16]


def _ver_states():
    return _load_json(os.path.join(_here(), ".版本状态.json"), {})


def _save_ver_states(states):
    with open(os.path.join(_here(), ".版本状态.json"), "w", encoding="utf-8") as f:
        json.dump(states, f, ensure_ascii=False, indent=2)


def _plugin_uid(plugin_dir):
    mf = _load_json(os.path.join(plugin_dir, "plugin.json"), {}) or {}
    return mf.get("id", os.path.basename(os.path.abspath(plugin_dir)))


def _snapshot(plugin_dir, tag="版本快照"):
    """把插件当前内容（除 versions/）存入 versions/v{N+1}，哈希无变化则跳过。"""
    root = os.path.abspath(plugin_dir)
    vdir = os.path.join(root, "versions")
    digest = _hash_tree(root)
    states = _ver_states()
    uid = _plugin_uid(plugin_dir)
    st = states.setdefault(uid, {"最新": 0, "条目": []})
    if st["条目"] and st["条目"][-1].get("哈希") == digest:
        return {"跳过": True, "哈希": digest, "最新": st["最新"]}
    n = st["最新"] + 1
    target = os.path.join(vdir, f"v{n}")
    os.makedirs(target, exist_ok=True)
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in ("versions",)]
        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            rel = os.path.relpath(fp, root)
            dst = os.path.join(target, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(fp, "rb") as src, open(dst, "wb") as out:
                out.write(src.read())
    st["最新"] = n
    st["条目"].append({"版本": n, "哈希": digest,
                       "时间": time.strftime("%Y-%m-%d %H:%M:%S"), "标签": tag})
    _save_ver_states(states)
    return {"新建": f"v{n}", "哈希": digest, "目录": os.path.relpath(target, root)}


def cmd_version(plugin_dir, sub, ver=None):
    root = os.path.abspath(plugin_dir)
    if sub == "快照":
        _out({"action": "version.快照", "plugin": _plugin_uid(plugin_dir),
              **_snapshot(plugin_dir)})
    if sub == "列表":
        st = _ver_states().get(_plugin_uid(plugin_dir), {"最新": 0, "条目": []})
        _out({"action": "version.列表", "plugin": _plugin_uid(plugin_dir),
              "最新": st["最新"], "条目": st["条目"],
              "当前哈希": _hash_tree(root)})
    if sub == "回滚":
        if not ver:
            _fail("invalid", "回滚需要版本号，如：version <插件目录> 回滚 1")
        states = _ver_states()
        uid = _plugin_uid(plugin_dir)
        st = states.get(uid)
        entry = next((e for e in (st or {}).get("条目", []) if e["版本"] == int(ver)), None)
        if entry is None:
            _fail("invalid", f"版本 v{ver} 不存在")
        src = os.path.join(root, "versions", f"v{ver}")
        # 安全：回滚前把当前现场留档为 wip/<时间戳>
        wip = os.path.join(root, "versions", "wip", time.strftime("%Y%m%d_%H%M%S"))
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in ("versions",)]
            for fn in filenames:
                fp = os.path.join(dirpath, fn)
                rel = os.path.relpath(fp, root)
                dst = os.path.join(wip, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(fp, "rb") as a, open(dst, "wb") as b:
                    b.write(a.read())
        # 恢复目标版本
        for dirpath, dirnames, filenames in os.walk(src):
            for fn in filenames:
                fp = os.path.join(dirpath, fn)
                rel = os.path.relpath(fp, src)
                dst = os.path.join(root, rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                with open(fp, "rb") as a, open(dst, "wb") as b:
                    b.write(a.read())
        after = _hash_tree(root)
        if after != entry["哈希"]:
            _fail("call_failed", f"回滚后哈希不匹配：现 {after} ≠ 目标 {entry['哈希']}")
        _out({"action": "version.回滚", "plugin": uid, "回滚到": f"v{ver}",
              "哈希": after, "现场留档": os.path.relpath(wip, root),
              "校验": "回读一致"})


# ---------------------------------------------------------------- PLG-004
def ensure_deps(deps, timeout=300):
    """逐依赖 import 探测，缺失才 pip install。返回结构化结果。"""
    if not deps:
        return {"missing": [], "installed": [], "rc": 0}
    import importlib
    missing = []
    for d in deps:
        name = d.split(">=")[0].split(">")[0].split("<")[0].split("==")[0].strip()
        try:
            importlib.import_module(name)
        except Exception:
            missing.append(d)
    if not missing:
        return {"missing": [], "installed": [], "rc": 0}
    r = subprocess.run([PY, "-m", "pip", "install", *missing],
                       capture_output=True, text=True, timeout=timeout)
    return {"missing": missing, "installed": missing if r.returncode == 0 else [],
            "rc": r.returncode, "tail": (r.stdout + r.stderr)[-200:]}


# ---------------------------------------------------------------- PLG-003
def _plugin_entry(mf, plugin_dir):
    """解析插件可执行入口。参考实现挂 demo_hello（src 布局，免安装直跑）。"""
    src_cli = os.path.join(plugin_dir, "src", "demo_hello", "cli.py")
    if mf.get("id") == "demo_hello" and os.path.exists(src_cli):
        return [PY, src_cli]
    return None


def _parse_cli_argv(op, kv):
    argv = [op]
    if "name" in kv:
        argv += ["--name", kv["name"]]
    if "sec" in kv:
        argv += ["--sec", kv["sec"]]
    return argv


def cmd_invoke(plugin_dir, op, kv=None, timeout=None):
    kv = kv or {}
    mf = _manifest(plugin_dir)
    pid = mf["id"]
    # 动态生命周期门禁：只有「已启用」放行（static 启用=true 只是初始声明）
    st = _read_state().get(pid, {}).get("状态", "未加载")
    if st != "已启用":
        _fail("call_failed", f"生命周期门禁：插件状态为 [{st}]，仅「已启用」可调用", plugin=pid, 状态=st)
    deps_res = ensure_deps(mf.get("依赖", []))
    if deps_res["rc"] != 0:
        _fail("call_failed", f"依赖安装失败：{deps_res['missing']}", detail=deps_res)
    entry = _plugin_entry(mf, plugin_dir)
    if entry is None:
        _fail("call_failed",
              f"未适配的命令解析：{pid}（参考实现仅挂 demo_hello；通用命令模板解析归 插件注册中心）")
    to = timeout or mf.get("超时秒", 60)
    # 隔离边界：完全独立子进程，崩溃/超时不影响本框架进程
    t0 = time.time()
    try:
        r = subprocess.run([*entry, *_parse_cli_argv(op, kv)],
                           capture_output=True, text=True, timeout=to)
    except subprocess.TimeoutExpired:
        _fail("timeout", f"插件操作超时（>{to}s）", plugin=pid, op=op, timeout秒=to)
    dt_ms = round((time.time() - t0) * 1000)
    stdout_txt = (r.stdout or "").strip()
    if r.returncode != 0:
        _fail("call_failed", f"插件进程退出码 {r.returncode}",
              plugin=pid, op=op, stderr_tail=((r.stderr or "").strip()[-300:]), 耗时ms=dt_ms)
    try:
        payload = json.loads(stdout_txt.splitlines()[-1])
    except Exception:
        _fail("call_failed", "插件输出不是合法 JSON", stdout_tail=stdout_txt[-300:])
    _out({"action": "invoke", "plugin": pid, "op": op, "result": payload,
          "deps": deps_res, "耗时ms": dt_ms})


# ---------------------------------------------------------------- selftest
def cmd_selftest(plugin_dir):
    """一键全链路自检：validate → 四态 → 正例/崩溃隔离/超时隔离/禁用拒绝 → unload。"""
    report = {"plugin": os.path.basename(os.path.abspath(plugin_dir)), "steps": []}

    def step(name, fn, expect_codes, detail=""):
        try:
            fn()
            ok, code = True, 0
        except SystemExit as e:
            ok, code = e.code in expect_codes, e.code
        report["steps"].append({"step": name, "ok": ok, "exit": code, "detail": detail})

    mf = _manifest(plugin_dir)
    # S1 manifest 校验（绿路径）
    step("S1 manifest校验", lambda: cmd_validate(plugin_dir), {0})
    # S2~S3 load → enable
    step("S2 load", lambda: cmd_lifecycle(plugin_dir, "load"), {0})
    step("S3 enable", lambda: cmd_lifecycle(plugin_dir, "enable"), {0})
    # S4 未启用应拒绝（先确保一个未启用态的对照：跳过，S8 覆盖）
    # S4 invoke 正例
    step("S4 invoke/greet 正例", lambda: cmd_invoke(plugin_dir, "greet", {"name": "验收员"}, 30), {0})
    # S5 info（依赖元数据回显，顺带验证 PLG-004 探测通过）
    step("S5 invoke/info 依赖探测", lambda: cmd_invoke(plugin_dir, "info", {}, 30), {0})
    # S6 崩溃隔离：exit 4 被框架捕获，宿主存活
    step("S6 invoke/crash 隔离", lambda: cmd_invoke(plugin_dir, "crash", {}, 30), {4},
         "崩溃被框架捕获为 call_failed，未拖垮宿主")
    # S7 超时隔离：sec=8 > timeout=2 → exit 5
    step("S7 invoke/hang 超时隔离", lambda: cmd_invoke(plugin_dir, "hang", {"sec": "8"}, 2), {5},
         "超时被框架捕获为 timeout，未拖垮宿主")
    # S8 禁用后调用门禁拒绝
    step("S8 disable", lambda: cmd_lifecycle(plugin_dir, "disable"), {0})
    step("S9 禁用态调用拒绝", lambda: cmd_invoke(plugin_dir, "greet", {}, 30), {4},
         "生命周期门禁生效")
    # S10 unload 收尾
    step("S10 unload", lambda: cmd_lifecycle(plugin_dir, "unload"), {0})

    ok_count = sum(1 for s in report["steps"] if s["ok"])
    report["summary"] = f"{ok_count}/{len(report['steps'])} 绿"
    report["all_green"] = ok_count == len(report["steps"])
    print(json.dumps(report, ensure_ascii=False, indent=2))


ACTIONS = ("load", "enable", "disable", "unload", "状态")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    action, pdir = sys.argv[1], sys.argv[2]
    rest = sys.argv[3:]
    if action == "validate":
        cmd_validate(pdir)
    elif action == "lifecycle":
        if not rest or rest[0] not in ACTIONS:
            _fail("invalid", f"lifecycle 需要 {ACTIONS} 之一")
        cmd_lifecycle(pdir, rest[0])
    elif action == "invoke":
        if not rest:
            _fail("invalid", "invoke 需要 op")
        op = rest[0]
        kv, to = {}, None
        i = 1
        while i < len(rest):
            a = rest[i]
            if a == "--timeout" and i + 1 < len(rest):
                to = float(rest[i + 1]); i += 2
            elif a == "--name" and i + 1 < len(rest):
                kv["name"] = rest[i + 1]; i += 2
            elif a == "--sec" and i + 1 < len(rest):
                kv["sec"] = rest[i + 1]; i += 2
            else:
                i += 1
        cmd_invoke(pdir, op, kv, timeout=to)
    elif action == "version":
        if not rest:
            _fail("invalid", "version 需要 快照|列表|回滚")
        cmd_version(pdir, rest[0], rest[1] if len(rest) > 1 else None)
    elif action == "selftest":
        cmd_selftest(pdir)
    else:
        print(__doc__)
        sys.exit(1)
