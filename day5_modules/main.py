# Day 5 模块拆分 demo —— 运行这个文件
# 同一个目录里：
#   config.ini        -> 配置数据（每行 键 = 值）
#   config_reader.py  -> read_config()（读文件，已写好最小实现）
#   result_writer.py  -> write_result()（写文件，已写好最小实现）
#   main.py           -> 把两个模块拼起来（你只需要 Run 它）
#
# 重点看：main.py 怎么 import 另外两个文件里的函数。
# 重要：要 Run 本文件（main.py），不要 Run config_reader.py。
# 在 PyCharm 里右键本文件 -> Run，或 Ctrl+Shift+F10。

import tempfile
from pathlib import Path

from config_reader import read_config
from result_writer import write_result

BASE_DIR = Path(__file__).parent


def demo():
    print("config.ini 的原始内容：")
    print((BASE_DIR / "config.ini").read_text(encoding="utf-8"))


def _check(title, got, want):
    ok = got == want
    print(f"{'✅' if ok else '❌'} {title}：期望 {want!r}，实际 {got!r}")
    return ok


def _safe(title, fn, want):
    try:
        return _check(title, fn(), want)
    except NotImplementedError:
        print(f"⬜ {title}：还没开始写")
        return False
    except Exception as e:
        print(f"❌ {title}：代码报错了 -> {type(e).__name__}: {e}")
        return False


def _write_and_read():
    """写到一个临时目录，避免污染你的 result.txt。"""
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "result.txt"
        n = write_result(["登录通过", "下单通过"], p)
        content = p.read_text(encoding="utf-8")
        return n, content


def self_check():
    print("=" * 52)
    print("Day 5 模块 demo 自检")
    print("=" * 52)

    total = 0
    total += _safe("read_config host",
                   lambda: read_config()["host"], "127.0.0.1")
    total += _safe("read_config port",
                   lambda: read_config()["port"], "8080")
    total += _safe("read_config timeout",
                   lambda: read_config()["timeout"], "5")
    total += _safe("write_result 写两行",
                   _write_and_read, (2, "登录通过\n下单通过\n"))

    print("-" * 52)
    print(f"模块 demo：{total} / 4")
    if total == 4:
        print("🎉 两个模块都通了，能 import 跨文件调用就算过。")
    else:
        print("还差一些，先做 read_config，再做 write_result。")


if __name__ == "__main__":
    demo()
    print()
    self_check()
