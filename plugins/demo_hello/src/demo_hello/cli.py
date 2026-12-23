"""demo_hello 插件 CLI：PLG 契约参考实现的最小载体。

op:
  greet  打招呼（参数 --name）
  info   环境信息（插件版本 / 依赖版本 / Python 版本）
  crash  故意抛异常（沙箱崩溃隔离测试用）
  hang   故意睡眠（沙箱超时测试用，--sec）
输出统一为单行 JSON（ensure_ascii=False），退出码 0 成功 / 1 失败。
"""
import argparse, json, sys, time

import packaging

__version__ = "1.0.1"


def _out(payload):
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="demo-hello")
    p.add_argument("--json", action="store_true", help="兼容插件命令模板约定（输出本就为 JSON）")
    sub = p.add_subparsers(dest="op", required=True)

    g = sub.add_parser("greet", help="打招呼")
    g.add_argument("--name", default="世界")
    sub.add_parser("info", help="环境信息")
    sub.add_parser("crash", help="崩溃注入（沙箱隔离测试）")
    h = sub.add_parser("hang", help="超时注入（沙箱超时测试）")
    h.add_argument("--sec", type=float, default=5.0)

    a = p.parse_args(argv)
    try:
        if a.op == "greet":
            return _out({"ok": True, "op": "greet",
                         "msg": f"你好，{a.name}！来自 demo_hello v{__version__}（依赖 packaging {packaging.__version__}）"})
        if a.op == "info":
            return _out({"ok": True, "op": "info", "plugin": "demo_hello",
                         "plugin_version": __version__, "packaging": packaging.__version__,
                         "python": sys.version.split()[0]})
        if a.op == "crash":
            raise RuntimeError("crash 注入：演示沙箱失败隔离")
        if a.op == "hang":
            time.sleep(a.sec)
            return _out({"ok": True, "op": "hang", "slept": a.sec})
    except Exception as e:  # noqa: BLE001 - 演示插件统一兜底返回错误 JSON
        print(json.dumps({"ok": False, "op": getattr(a, "op", "?"), "error": str(e)},
                         ensure_ascii=False), file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
