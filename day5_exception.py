# ============================================================
# Day 5 作业：异常处理（try / except / else / finally / raise）
# 对应课程：1-26（异常捕获）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================

import tempfile
from pathlib import Path


# ------------------------------------------------------------
# 练习 1（必做）：安全除法
# ------------------------------------------------------------
# def safe_divide(a, b):
#     """除法；除数为 0 时不抛异常，返回 "除数不能为0"。
#
#     例：safe_divide(6, 3) -> 2.0
#         safe_divide(1, 0) -> "除数不能为0"
#
#     提示：除法可能抛什么异常？把可能出错的那行放进 try，用对应的异常类型兜住。
#     """
#     raise NotImplementedError("练习1 还没写")
def safe_divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "除数不能为0"

# ------------------------------------------------------------
# 练习 2（必做）：安全转整数
# ------------------------------------------------------------
# def safe_int(text):
#     """把字符串转 int；转换失败返回 None（不抛异常）。
#
#     例：safe_int("42") -> 42
#         safe_int("abc") -> None
#         safe_int("3.5") -> None
#
#     提示：用 int() 转换失败时会抛什么异常？捕获它并返回 None。
#     """
#     raise NotImplementedError("练习2 还没写")
def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None
# ------------------------------------------------------------
# 练习 3（必做）：文件不存在兜底
# ------------------------------------------------------------
# def read_text_or_default(path):
#     """读取文本文件内容；文件不存在时返回空字符串 ""。
#
#     例：文件内容为 "你好" -> "你好"
#         文件不存在 -> ""
#
#     提示：打开不存在的文件会抛什么异常？捕获它返回空字符串；打开时记得指定编码。
#     """
#     raise NotImplementedError("练习3 还没写")
def read_text_or_default(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""

# ------------------------------------------------------------
# 练习 4（必做）：失败重试
# ------------------------------------------------------------
# def retry_call(func, times=3):
#     """最多调用 func() times 次，直到它不抛异常；成功返回 func 的返回值。
#     如果 times 次都失败，把最后一次的异常继续抛出去。
#
#     例（模拟网络不稳定）：
#         attempts = [0]
#         def flaky():
#             attempts[0] += 1
#             if attempts[0] < 3:
#                 raise ConnectionError("网络失败")
#             return "ok"
#         retry_call(flaky, 3) -> "ok"      且 attempts[0] == 3
#
#     提示：
#       - 把调用放进 try 里；失败就记录下来继续下一轮
#       - 全部失败时，把最后一次异常重新抛出（想一想用什么 raise 什么）
#     """
#     raise NotImplementedError("练习4 还没写")
def retry_call(func, times=3):
    last=None
    for i in range(times):
        try:
            return func()
        except Exception as n:
            last=n
    raise last

# ------------------------------------------------------------
# 练习 5（选做）：主动抛异常
# ------------------------------------------------------------
def check_age(age):
    """0 <= age <= 150 返回 age 本身；否则主动抛 ValueError("年龄不合法")。

    例：check_age(20) -> 20
        check_age(200) -> 抛 ValueError，消息是 "年龄不合法"

    提示：先用 if 判断条件是否合法；不合法时用 raise 主动抛异常，异常消息按题目要求写。
    """
    raise NotImplementedError("练习5 还没写")


# ------------------------------------------------------------
# 演示：四个块谁先谁后
# ------------------------------------------------------------
def demo():
    try:
        print("try: 准备做除法")
        print("结果:", 1 / 0)
    except ZeroDivisionError:
        print("except: 抓到除零")
    else:
        print("else: 没出错才会执行")
    finally:
        print("finally: 不管出没出错都执行")


# ------------------------------------------------------------
# 自检（不用改，直接跑）
# ------------------------------------------------------------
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


def _raises(fn, exc_name):
    """调用 fn，看它有没有抛指定名字的异常。"""
    try:
        fn()
    except NotImplementedError:
        raise
    except Exception as e:
        return type(e).__name__ == exc_name
    return False


def _read_existing():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "note.txt"
        p.write_text("你好", encoding="utf-8")
        return read_text_or_default(p)


def _missing_path():
    with tempfile.TemporaryDirectory() as d:
        return str(Path(d) / "不存在的文件.txt")


def _retry_success():
    attempts = [0]

    def flaky():
        attempts[0] += 1
        if attempts[0] < 3:
            raise ConnectionError("网络失败")
        return "ok"

    return retry_call(flaky, 3), attempts[0]


def _retry_fail():
    calls = [0]

    def always_fail():
        calls[0] += 1
        raise ValueError("always")

    try:
        retry_call(always_fail, 2)
    except ValueError:
        return calls[0]
    return "没有抛异常"


def self_check():
    print("=" * 52)
    print("Day 5 自检：异常处理")
    print("=" * 52)

    passed = 0
    passed += _safe("练习1 safe_divide(6,3)", lambda: safe_divide(6, 3), 2.0)
    passed += _safe("练习1 safe_divide(1,0)", lambda: safe_divide(1, 0), "除数不能为0")

    passed += _safe("练习2 safe_int('42')", lambda: safe_int("42"), 42)
    passed += _safe("练习2 safe_int('abc')", lambda: safe_int("abc"), None)
    passed += _safe("练习2 safe_int('3.5')", lambda: safe_int("3.5"), None)

    passed += _safe("练习3 读存在的文件", _read_existing, "你好")
    passed += _safe("练习3 文件不存在返回空串",
                    lambda: read_text_or_default(_missing_path()), "")

    passed += _safe("练习4 第 3 次成功", _retry_success, ("ok", 3))
    passed += _safe("练习4 全部失败（抛 ValueError，调用 2 次）",
                    _retry_fail, 2)

    print("-" * 52)
    print(f"必做部分：{passed} / 9")
    if passed == 9:
        print("🎉 必做全过，Day 5 异常部分达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    e1 = _safe("练习5 check_age(200) 抛 ValueError",
               lambda: _raises(lambda: check_age(200), "ValueError"), True)
    e2 = _safe("练习5 check_age(20)", lambda: check_age(20), 20)
    print(f"选做部分：{'通过' if (e1 and e2) else '未完成（不影响达标）'}")


if __name__ == "__main__":
    demo()
    print()
    self_check()
