# ============================================================
# Day 3 作业：循环（for / range / while / break / continue）
# 对应课程：1-9 ~ 1-12（for 循环、range、循环案例、while 循环）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================


# ------------------------------------------------------------
# 练习 1（必做）：1 到 n 累加
# ------------------------------------------------------------
# def sum_1_to_n(n):
#     """返回 1+2+...+n 的和（n <= 0 时返回 0）。
#
#     例：sum_1_to_n(5) -> 15     1+2+3+4+5
#         sum_1_to_n(1) -> 1
#         sum_1_to_n(0) -> 0
#
#     提示：
#       - 需要一个"存钱罐"变量，初始值应该是多少？
#       - 循环从 1 到 n；range 的右边不包含，注意 +1
#       - 不许用公式偷懒，这题就是练循环
#     """
#     raise NotImplementedError("练习1 还没写")
def sum_1_to_n(n):
    total=0
    for i in range(1,n+1):
        total=total+i
    return total

# ------------------------------------------------------------
# 练习 2（必做）：统计个数
# ------------------------------------------------------------
# def count_multiples(n, k):
#     """返回 1~n 里能被 k 整除的数的个数。
#
#     例：count_multiples(10, 3) -> 3      3、6、9
#         count_multiples(100, 7) -> 14
#         count_multiples(5, 10) -> 0
#
#     提示：
#       - 循环 + if 的组合，这是最常见的搭配
#       - 怎么判断"能被 k 整除"？
#       - 准备一个计数器，满足条件时加一
#     """
#     raise NotImplementedError("练习2 还没写")
def count_multiples(n, k):
    count=0
    for i in range(1,n+1):
        if i%k ==0:
            count +=1
    return count

# # ------------------------------------------------------------
# # 练习 3（必做）：阶乘（用 while 写）再练
# # ------------------------------------------------------------
# def factorial(n):
#     """返回 n! = 1*2*3*...*n，其中 factorial(0) = 1。
#
#     例：factorial(5) -> 120
#         factorial(0) -> 1
#         factorial(1) -> 1
#
#     提示：
#       - 这题请用 while 循环写，体会和 for 的区别
#       - 乘法型累加的初始值不是 0，想想应该是多少
#       - 每轮先乘上当前值，再让计数减一；什么时候停下来？
#     """
#     raise NotImplementedError("练习3 还没写")
def factorial(n):
    count=1
    for i in range(1,n+1):
        count=count*i
    return count

# ------------------------------------------------------------
# 练习 4（必做）：找第一个（break）再练
# ------------------------------------------------------------
# def first_divisible(n, k):
#     """在 1~n 里找第一个能被 k 整除的数，返回它；找不到返回 None。
#
#     例：first_divisible(10, 4) -> 4
#         first_divisible(5, 6)  -> None
#         first_divisible(7, 1)  -> 1
#
#     提示：
#       - 要求用 for + break：找到就立刻停，别再空转
#       - "找不到"怎么表达？想一想循环什么时候算"正常走完"
#     """
#     raise NotImplementedError("练习4 还没写")
def first_divisible(n, k):
    for i in range(1,n+1):
        if i%k==0:
            return i
    return None

# ------------------------------------------------------------
# 练习 5（必做）：打印星星（嵌套循环预告）
# ------------------------------------------------------------
# def stars(n):
#     """返回一个多行字符串：第 1 行 1 颗星，第 2 行 2 颗……第 n 行 n 颗。
#
#     例：stars(3) -> "★\\n★★\\n★★★"
#         stars(0) -> ""
#
#     提示：
#       - 外层循环决定"第几行"，第 i 行有 i 颗星
#       - 每行是一个字符串；想一想字符串能不能重复拼接
#       - 把每行收集起来，最后用换行符连接
#     """
#     raise NotImplementedError("练习5 还没写")
def stars(n):
    rows=[]
    for i in range(1,n+1):
        rows.append("★"*i)
    return "\n".join(rows)
# ------------------------------------------------------------
# 练习 6（选做）：乘法表（真·嵌套循环）
# ------------------------------------------------------------
def table_9x9(n):
    """返回列表：第 i 个元素是第 i 行乘法表（从 1×1 到 n×n 的下三角）。

    例：table_9x9(2) -> ["1×1=1", "2×1=2 2×2=4"]

    提示：
      - 需要两层循环：外面控制行 i，里面控制列 j（第 i 行有 i 个式子）
      - 一行里的各项用空格连接；每项的格式看上面的例子
    """
    raise NotImplementedError("练习6（选做）还没写")


# ------------------------------------------------------------
# 演示（不用改，直接跑，先感受一下）
# ------------------------------------------------------------
def demo():
    print("range 的三种用法：")
    print("  range(5)      ->", list(range(5)))
    print("  range(1, 6)   ->", list(range(1, 6)))
    print("  range(1, 10, 2) ->", list(range(1, 10, 2)))

    print("\nbreak 和 continue 的区别：")
    for i in range(1, 6):
        if i == 3:
            break          # 立刻跳出整个循环，后面的 4、5 都不跑了
        print("  break 版:", i)

    for i in range(1, 6):
        if i == 3:
            continue       # 只跳过 3 这一圈，4、5 照跑
        print("  continue 版:", i)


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
    print("Day 3 自检")
    print("=" * 52)

    total = 0
    total += _safe("练习1 sum_1_to_n(5)", lambda: sum_1_to_n(5), 15)
    total += _safe("练习1 sum_1_to_n(1)", lambda: sum_1_to_n(1), 1)
    total += _safe("练习1 sum_1_to_n(0)", lambda: sum_1_to_n(0), 0)

    total += _safe("练习2 count_multiples(10,3)", lambda: count_multiples(10, 3), 3)
    total += _safe("练习2 count_multiples(100,7)", lambda: count_multiples(100, 7), 14)
    total += _safe("练习2 count_multiples(5,10)", lambda: count_multiples(5, 10), 0)

    total += _safe("练习3 factorial(5)", lambda: factorial(5), 120)
    total += _safe("练习3 factorial(0)", lambda: factorial(0), 1)
    total += _safe("练习3 factorial(1)", lambda: factorial(1), 1)

    total += _safe("练习4 first_divisible(10,4)", lambda: first_divisible(10, 4), 4)
    total += _safe("练习4 first_divisible(5,6)", lambda: first_divisible(5, 6), None)
    total += _safe("练习4 first_divisible(7,1)", lambda: first_divisible(7, 1), 1)

    total += _safe("练习5 stars(3)", lambda: stars(3), "★\n★★\n★★★")
    total += _safe("练习5 stars(0)", lambda: stars(0), "")

    print("-" * 52)
    print(f"必做部分：{total} / 14")
    if total == 14:
        print("🎉 必做全过，Day 3 达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    extra = _safe("练习6 table_9x9(2)", lambda: table_9x9(2), ["1×1=1", "2×1=2 2×2=4"])
    print(f"选做部分：{'通过' if extra else '未完成（不影响达标）'}")


if __name__ == "__main__":
    demo()
    print()
    self_check()
