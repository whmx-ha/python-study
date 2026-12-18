"""Day 1 · Python 基础练习
对应课程：1-1 环境安装 / 1-2 注释和变量 / 1-3 字符串输出 / 1-4 字符串输入

怎么玩：
    1. 找到下面 4 个 TODO，把 pass 换成你自己的代码（函数名和参数别改）
    2. Ctrl+S 保存，然后点右上角绿色三角运行，看自检结果
    3. 4 个函数全部 ✅，并且能用自己的话讲清原理 = Day 1 达标
"""
from operator import truediv


# ============================================================
# 练习 1：三个数里的最大值
# ============================================================
# def max_of_three(a, b, c):
#     """返回 a、b、c 中最大的那个数。
#
#     例：max_of_three(3, 9, 5) -> 9
#
#     提示：先想好两个数怎么比较，再拿较大的那个和第三个数比；也可以想想 Python 有没有现成的"挑最大"的办法。
#     """
#     # TODO: 在这里写你的代码（写完把下面这行 raise 删掉）
#
def max_of_three(a, b, c):
    if a>=b and a>=c:
        return a
    elif b >=a and b>= c :
        return b
    else:
        return c
print(max_of_three(1,2,3))
# ============================================================
# 练习 2：判断奇偶数
# ============================================================
# def is_even(n):
#     """如果 n 是偶数返回 True，是奇数返回 False。
#
#     例：is_even(4) -> True, is_even(7) -> False
#
#     提示：偶数除以 2 的余数是多少？在 Python 里用哪个运算符求余？把判断结果直接返回。
#     """
#     # TODO
#     raise NotImplementedError("还没写，删掉这一行开始")
def is_even(n):
    return n%2==0
print(is_even(3))


# ============================================================
# 练习 3：BMI 计算器
# ============================================================
# def bmi(weight_kg, height_m):
#     """返回 (BMI 数值, 结论字符串)，BMI 保留一位小数。
#
#     公式：BMI = 体重(kg) / 身高(m) 的平方
#     结论标准（中国成人）：
#         < 18.5          偏瘦
#         18.5 ~ 23.9     正常
#         24 ~ 27.9       超重
#         >= 28           肥胖
#
#     例：bmi(70, 1.75) -> (22.9, "正常")
#
#     提示：平方在 Python 里怎么写？保留一位小数查一下 round 的用法；条件按从低到高的顺序判断。
#     """
#     # TODO
#    # raise NotImplementedError("还没写，删掉这一行开始")
def bmi(weight_kg, height_m):
    bmi_v=weight_kg/(height_m*height_m)
    bmi_v = round(bmi_v,1)
    if bmi_v< 18.5:
            return (bmi_v,"偏瘦")
    elif bmi_v>=18.5 and bmi_v<24:
            return (bmi_v, "正常")
    elif bmi_v >=24 and bmi_v<28:
            return (bmi_v, "超重")
    else:
            return (bmi_v,"肥胖")
print(bmi(59,1.89))
# ============================================================
# 练习 4：人民币大写（简化版）再练
# ============================================================
_DIGITS = "零壹贰叁肆伍陆柒捌玖"


# def rmb_upper(amount):
#     """把金额转成中文大写，支持 0.01 ~ 99999.99，结果精确到分。
#
#     例：rmb_upper(1234.56) -> "壹仟贰佰叁拾肆元伍角陆分"
#         rmb_upper(100.00) -> "壹佰元整"
#         rmb_upper(0.05)  -> "伍分"
#
#     提示（这题难度最高，卡住就看这里）：
#       1. 先 amount = round(amount * 100) 变成“分”，变成整数就不怕小数误差
#       2. 从个位开始，用 // 和 % 一位一位拆出来
#       3. 单位从低到高：分、角、元、拾、佰、仟、万
#       4. 末尾没有角分就叫“整”；中间连续的 0 只读一个“零”
#       5. 先把最简单的 100.00 -> 壹佰元整 跑通，再慢慢补
#     """
#     # TODO
#     raise NotImplementedError("还没写，删掉这一行开始")
_DIGITS = "零壹贰叁肆伍陆柒捌玖"
def rmb_upper(amount):
    amount=round(amount*100)
    wan = amount//1000000%10
    qian = amount // 100000 % 10  # 仟位
    bai = amount // 10000 % 10  # 佰位
    shi = amount // 1000 % 10  # 拾位
    ge = amount // 100 % 10  # 个位
    jiao = amount // 10 %10 # 角
    fen = amount % 10  # 分
    return amount
print(_DIGITS[2])    # 看是不是 贰
# ============================================================
# 练习 5（已写好，直接运行体验）：交互式自我介绍
# ============================================================
def self_intro():
    """会停下来等你输入，输入完回车就行。"""
    name = input("你叫什么名字？")
    age = input("你今年多大？")
    goal = input("你学 Python 最想做成什么？")

    print(f"\n你好，{name}！{age} 岁开始学编程一点都不晚。")
    print(f"祝你早日做出自己的「{goal}」，加油！")

# ============================================================
# 自检程序（不用改，直接运行看结果）
# ============================================================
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
    print("Day 1 自检")
    print("=" * 52)
    results = [
        _safe("练习1 最大值", lambda: max_of_three(3, 9, 5), 9),
        _safe("练习1 最大值", lambda: max_of_three(-1, -8, -3), -1),
        _safe("练习2 偶数", lambda: is_even(4), True),
        _safe("练习2 奇数", lambda: is_even(7), False),
        _safe("练习3 BMI", lambda: bmi(70, 1.75), (22.9, "正常")),
        _safe("练习3 BMI", lambda: bmi(50, 1.70), (17.3, "偏瘦")),
        _safe("练习4 大写", lambda: rmb_upper(1234.56), "壹仟贰佰叁拾肆元伍角陆分"),
        _safe("练习4 大写", lambda: rmb_upper(100.00), "壹佰元整"),
        _safe("练习4 大写", lambda: rmb_upper(0.05), "伍分"),
    ]

    done = sum(results)
    print("-" * 52)
    print(f"完成进度：{done} / {len(results)}")

    if done == len(results):
        print("\n🎉 全部通过，Day 1 达标！")
        print("接下来跑一下自我介绍，感受下 input/print：\n")
        self_intro()
    else:
        print("\n先挑一个最容易的写，跑通了再下一个。改完 Ctrl+S 再运行。")


if __name__ == "__main__":
    self_check()
