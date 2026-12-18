# ============================================================
# Day 4 作业：元组 + 集合 + 通用操作 + 函数基础
# 对应课程：1-17 ~ 1-21（元组集合、通用操作、函数基础、函数案例、第三天作业讲解）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================


# ------------------------------------------------------------
# 练习 1（必做）：三个变量交换
# ------------------------------------------------------------
# def swap3(a, b, c):
#     """把 a、b、c 三个值反过来，返回 (c, b, a)。
#
#     例：swap3(1, 2, 3) -> (3, 2, 1)
#         swap3("a", "b", "c") -> ("c", "b", "a")
#
#     提示：想想 Python 的元组赋值能不能一步完成交换？三个值同理。
#     """
#     raise NotImplementedError("练习1 还没写")
def swap3(a, b, c):
    return c,b,a

# ------------------------------------------------------------
# 练习 2（必做）：两个列表的交集
# ------------------------------------------------------------
# def common_items(a, b):
#     """返回两个列表的公共元素：去重、从小到大排序。
#
#     例：common_items([1, 2, 3], [2, 3, 4]) -> [2, 3]
#         common_items([1, 1, 2], [1]) -> [1]
#
#     提示：
#       - 集合的运算能快速求交集
#       - 结果要去重并从小到大排序，想一想 set 和 sorted 怎么配合
#     """
#     raise NotImplementedError("练习2 还没写")
def common_items(a, b):
    seta = set(a)
    setb = set(b)
    common = seta & setb
    return sorted(common)

# ------------------------------------------------------------
# 练习 3（必做）：去重并保持顺序
# ------------------------------------------------------------
# def unique_order(items):
#     """列表去重，保持第一次出现的顺序。
#
#     例：unique_order([1, 2, 1, 3, 2]) -> [1, 2, 3]
#         unique_order([3, 3, 3]) -> [3]
#         unique_order([]) -> []
#
#     提示：
#       - set 可以去重但会打乱顺序
#       - 想一个办法在去重的同时记录"谁已经出现过"，并保持原顺序输出
#     """
#     raise NotImplementedError("练习3 还没写")
def unique_order(items):
    l= []
    for i in items:
        if i not in l:
            l.append(i)
    return l

# ------------------------------------------------------------
# 练习 4（必做）：列表求和（不用 sum）
# ------------------------------------------------------------
# def sum_list(nums):
#     """返回列表所有元素的和，不许用 sum()。空列表返回 0。
#
#     例：sum_list([1, 2, 3, 4]) -> 10
#         sum_list([]) -> 0
#
#     提示：不能用 sum；用循环把每个元素累加到一个累加变量里。
#     """
#     raise NotImplementedError("练习4 还没写")
def sum_list(nums):
    n=0
    for i in nums:
        n+=i
    return n

# ------------------------------------------------------------
# 练习 5（必做）：求最大值（不用 max）
# ------------------------------------------------------------
# def max_value(nums):
#     """返回列表最大值，不许用 max()。空列表返回 None。
#
#     例：max_value([3, 1, 9]) -> 9
#         max_value([-5, -2, -8]) -> -2
#         max_value([]) -> None
#
#     提示：
#       - 空列表要特殊处理
#       - 用第一个元素当"擂主"，后面每个元素都比一比
#       - 想想为什么初始值不能直接设成 0
#     """
#     raise NotImplementedError("练习5 还没写")
def max_value(nums):
    if not nums:
        return None
    best=nums[0]
    for n in nums[1:]:
        if n>best:
            best=n
    return best

# ------------------------------------------------------------
# 练习 6（必做）：判断奇偶
# ------------------------------------------------------------
# def is_even(n):
#     """n 是偶数返回 True，否则返回 False。
#
#     例：is_even(4) -> True；is_even(7) -> False；is_even(0) -> True
#
#     提示：偶数除以 2 余数是几？把判断写成表达式直接返回。
#     """
#     raise NotImplementedError("练习6 还没写")
def is_even(n):
    return n%2==0

# ------------------------------------------------------------
# 练习 7（必做）：字符串反转
# ------------------------------------------------------------
# def reverse_text(s):
#     """返回反转后的字符串。
#
#     例：reverse_text("abc") -> "cba"
#         reverse_text("测试") -> "试测"
#         reverse_text("") -> ""
#
#     提示：字符串切片可以倒着取；也可以循环从后往前拼。
#     """
#     raise NotImplementedError("练习7 还没写")
def reverse_text(s):
    return s[::-1]

# ------------------------------------------------------------
# 练习 8（选做）：循环左移
# ------------------------------------------------------------
# def rotate(nums, k):
#     """列表循环左移 k 位，返回新列表（不许修改传进来的 nums）。
#
#     例：rotate([1, 2, 3, 4, 5], 2) -> [3, 4, 5, 1, 2]
#         rotate([1, 2, 3], 0) -> [1, 2, 3]
#         rotate([1, 2, 3], 5) -> [3, 1, 2]   # 5 % 3 = 2，等于左移 2 位
#         rotate([], 3) -> []
#
#     提示：
#       - 先处理空列表和 k 大于长度的情况（想想取余能做什么）
#       - 把原列表从中间切成两段，再交换顺序拼起来
#     """
#     raise NotImplementedError("练习8 还没写")
def rotate(nums, k):
    if not nums:
        return []
    k= k % len(nums)
    t= nums[:k]
    w= nums[k:]
    return w+t

# ------------------------------------------------------------
# 演示：跑一遍看懂容器和切片
# ------------------------------------------------------------
def demo():
    t = (1, 2, 3)
    a, b, c = t                       # 元组拆包
    print("元组拆包:", a, b, c)

    s1 = {1, 2, 3}
    s2 = {2, 3, 4}
    print("集合 交集:", s1 & s2, "并集:", s1 | s2, "差集:", s1 - s2)

    nums = [0, 1, 2, 3, 4]
    print("切片 nums[1:4]:", nums[1:4], " 倒序 nums[::-1]:", nums[::-1])
    print("原地排序 sort 与返回新列表 sorted 的区别：")
    x = [3, 1, 2]
    y = sorted(x)
    print("  sorted(x) 得到", y, "，x 还是", x)
    x.sort()
    print("  x.sort() 之后 x 变成", x)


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


def self_check():
    print("=" * 52)
    print("Day 4 自检")
    print("=" * 52)

    total = 0
    total += _safe("练习1 swap3(1,2,3)", lambda: swap3(1, 2, 3), (3, 2, 1))
    total += _safe("练习1 swap3('a','b','c')", lambda: swap3("a", "b", "c"), ("c", "b", "a"))

    total += _safe("练习2 common_items([1,2,3],[2,3,4])",
                   lambda: common_items([1, 2, 3], [2, 3, 4]), [2, 3])
    total += _safe("练习2 common_items([1,1,2],[1])",
                   lambda: common_items([1, 1, 2], [1]), [1])

    total += _safe("练习3 unique_order([1,2,1,3,2])",
                   lambda: unique_order([1, 2, 1, 3, 2]), [1, 2, 3])
    total += _safe("练习3 unique_order([])", lambda: unique_order([]), [])

    total += _safe("练习4 sum_list([1,2,3,4])", lambda: sum_list([1, 2, 3, 4]), 10)
    total += _safe("练习4 sum_list([])", lambda: sum_list([]), 0)

    total += _safe("练习5 max_value([3,1,9])", lambda: max_value([3, 1, 9]), 9)
    total += _safe("练习5 max_value([])", lambda: max_value([]), None)

    total += _safe("练习6 is_even(4)", lambda: is_even(4), True)
    total += _safe("练习6 is_even(7)", lambda: is_even(7), False)

    total += _safe("练习7 reverse_text('abc')", lambda: reverse_text("abc"), "cba")
    total += _safe("练习7 reverse_text('')", lambda: reverse_text(""), "")

    print("-" * 52)
    print(f"必做部分：{total} / 14")
    if total == 14:
        print("🎉 必做全过，Day 4 达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    e1 = _safe("练习8 rotate([1,2,3,4,5], 2)",
               lambda: rotate([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2])
    e2 = _safe("练习8 rotate([1,2,3], 0)", lambda: rotate([1, 2, 3], 0), [1, 2, 3])
    print(f"选做部分：{'通过' if (e1 and e2) else '未完成（不影响达标）'}")


if __name__ == "__main__":
    demo()
    print()
    self_check()
