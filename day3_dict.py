# ============================================================
# Day 3 补充：字典 + 猜数字 / 随机数
# 对应课程：1-16（字典操作）；猜数字/随机数案例对应 1-10 / 1-11 的循环案例
# 说明：原计划 Day 3 = 循环 + 字典，输出物叫 day3_loops_dict.py。
#       之前的 day3_loops.py 只覆盖了循环部分，这份补上字典 + 猜数字/随机数。
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================

import random


# ------------------------------------------------------------
# 练习 1（必做）：字典合并
# ------------------------------------------------------------
# def merge_dicts(a, b):
#     """合并两个字典，返回新字典（不许修改 a、b）；b 里同名的键覆盖 a。
#
#     例：merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4})
#            -> {"a": 1, "b": 3, "c": 4}
#         merge_dicts({}, {"x": 1}) -> {"x": 1}
#     raise NotImplementedError("练习1 还没写")
# def merge_dicts(a, b):
#     result = a.copy()
#     result.update(b)
#     return result
def merge_dicts(a, b):
    return {**a, **b}
# ------------------------------------------------------------
# 练习 2（必做）：统计字符频率
# ------------------------------------------------------------
# def char_frequency(text):
#     """统计字符串里每个字符出现的次数，忽略空格，返回字典。
#
#     例：char_frequency("hello") -> {"h": 1, "e": 1, "l": 2, "o": 1}
#         char_frequency("a b a") -> {"a": 2, "b": 1}
#         char_frequency("") -> {}
#
#     raise NotImplementedError("练习2 还没写")
def char_frequency(text):
    c = {}
    for ch in text:
        if ch == " ":
            continue
        if ch in c:
            c[ch] = c[ch] + 1
        else:
            c[ch] = 1
    return c

# ------------------------------------------------------------
# 练习 3（必做）：嵌套字典取值（用户 → 订单列表）
# ------------------------------------------------------------
# def order_total(user):
#     """用户字典里 orders 是订单列表，每个订单有 amount。返回所有订单金额之和。
#
#     例：user = {"name": "张三",
#                "orders": [{"id": 1, "amount": 99.5},
#                           {"id": 2, "amount": 20}]}
#         order_total(user) -> 119.5
#         order_total({"name": "李四", "orders": []}) -> 0
#         order_total({"name": "王五"}) -> 0      # 没有 orders 键
#
#     提示：
#       - 先想清楚怎么从嵌套字典里拿到订单列表（如果没有这个键呢？）
#       - 再遍历每条订单，把 amount 加起来；空列表或没有 orders 键都返回 0
#     """
#     raise NotImplementedError("练习3 还没写")
def order_total(user):
    orders = user.get("orders", [])
    n= 0
    for i in orders:
        n+= i["amount"]
    return n

# ------------------------------------------------------------
# 练习 4（必做）：猜数字的判断逻辑
# ------------------------------------------------------------
# def guess_hint(secret, guess):
#     """猜数字：guess 比 secret 大返回 "太大"，小返回 "太小"，相等返回 "正确"。
#
#     例：guess_hint(50, 70) -> "太大"
#         guess_hint(50, 20) -> "太小"
#         guess_hint(50, 50) -> "正确"
#     """
#     raise NotImplementedError("练习4 还没写")
def guess_hint(secret, guess):
    if guess > secret:
        return "太大"
    elif guess < secret:
        return "太小"
    else:
        return "正确"

# ------------------------------------------------------------
# 练习 5（选做）：随机数案例
# ------------------------------------------------------------
# def random_numbers(n):
#     """返回 n 个 1~100 的随机整数构成的列表（用 random.randint）。
#
#     例：random_numbers(5) -> 长度 5，每个都在 1~100
#         random_numbers(0) -> []
#
#     提示：
#       - 用 random 模块生成 1~100 的随机整数
#       - 循环 n 次，把结果收集到列表里；n 为 0 返回空列表
#     """
#     raise NotImplementedError("练习5 还没写")


# ------------------------------------------------------------
# 练习 6（选做）：交互式猜数字游戏（不参与自检，自己 Run 玩）
# ------------------------------------------------------------
# def play_guess_game():
#     """交互式猜数字：程序随机想一个 1~100 的数，你一直猜直到猜中。
#
#     提示：
#       - 用 random 生成一个 1~100 的秘密数字
#       - 用 while 循环不断读入猜测（注意 input 拿到的是字符串）
#       - 用你写的 guess_hint 给提示，猜中就退出循环
#     """
#     raise NotImplementedError("选做：play_guess_game 还没写")


# ------------------------------------------------------------
# 演示
# ------------------------------------------------------------
def demo():
    user = {"name": "张三",
            "orders": [{"id": 1, "amount": 99.5},
                       {"id": 2, "amount": 20}]}
    print("嵌套字典示例：user['orders'][0]['amount'] =", user["orders"][0]["amount"])
    print("字典一句话：key -> value 的查表；查不到用 .get(key, 默认值) 兜底。")
    print("猜数字：while True + input + break；secret = random.randint(1, 100)")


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


def _rand_ok():
    nums = random_numbers(5)
    return len(nums) == 5 and all(isinstance(x, int) and 1 <= x <= 100 for x in nums)


def self_check():
    print("=" * 52)
    print("Day 3 自检：字典 + 猜数字 / 随机数")
    print("=" * 52)

    passed = 0
    passed += _safe("练习1 merge_dicts",
                    lambda: merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}),
                    {"a": 1, "b": 3, "c": 4})
    passed += _safe("练习1 merge_dicts 空字典",
                    lambda: merge_dicts({}, {"x": 1}), {"x": 1})

    passed += _safe("练习2 char_frequency('hello')",
                    lambda: char_frequency("hello"),
                    {"h": 1, "e": 1, "l": 2, "o": 1})
    passed += _safe("练习2 char_frequency('a b a')",
                    lambda: char_frequency("a b a"), {"a": 2, "b": 1})
    passed += _safe("练习2 char_frequency('')", lambda: char_frequency(""), {})

    passed += _safe("练习3 order_total 两单",
                    lambda: order_total({"name": "张三",
                                         "orders": [{"id": 1, "amount": 99.5},
                                                    {"id": 2, "amount": 20}]}),
                    119.5)
    passed += _safe("练习3 order_total 空订单",
                    lambda: order_total({"name": "李四", "orders": []}), 0)
    passed += _safe("练习3 order_total 没有 orders 键",
                    lambda: order_total({"name": "王五"}), 0)

    passed += _safe("练习4 guess_hint 太大", lambda: guess_hint(50, 70), "太大")
    passed += _safe("练习4 guess_hint 太小", lambda: guess_hint(50, 20), "太小")
    passed += _safe("练习4 guess_hint 正确", lambda: guess_hint(50, 50), "正确")

    print("-" * 52)
    print(f"必做部分：{passed} / 11")
    if passed == 11:
        print("🎉 必做全过，Day 3 字典部分达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    e1 = _safe("练习5 random_numbers(5) 长度和范围", _rand_ok, True)
    e2 = _safe("练习5 random_numbers(0)", lambda: random_numbers(0), [])
    print(f"选做部分：{'通过' if (e1 and e2) else '未完成（不影响达标）'}")
    print("练习6 猜数字游戏不影响自检，想玩自己 Run play_guess_game()")


if __name__ == "__main__":
    demo()
    print()
    self_check()
