"""Day 2 · 运算符 + 条件判断（if / elif / else + 嵌套）
对应课程：1-5 运算符介绍 / 1-6 逻辑运算IF / 1-7 IF嵌套 / 1-8 第一天作业讲解

怎么玩：
    1. 找到 5 个必做的 raise NotImplementedError，把它和箭头那一行删掉，写你自己的代码
       （函数名、参数、返回值类型都别改，自检程序靠它们对答案）
    2. Ctrl+S 保存，点右上角绿色三角运行，看自检结果
    3. 必做 5 题全部 ✅，并且能口述"if 和 elif 的区别" = Day 2 达标
    4. 最后那个 triangle_type 是选做，今天没余力可以不做，不影响达标

规矩：
    - 函数里面不要留 print 调试，调完删掉；输出只从最下面的 self_check() 出来，否则结果会被冲乱
    - 自检里带了负数、边界值、越界值，这些才是真会挂的地方
"""


# ============================================================
# 练习 1（必做）：闰年判断  —— 逻辑运算符 and / or / not
# ============================================================
# def is_leap(year):
#     """判断 year 是不是闰年，返回 True 或 False。
#
#     规则（三条要一起用，顺序很重要）：
#         1. 能被 4 整除             -> 可能是闰年
#         2. 但能被 100 整除的       -> 不是闰年（如 1900）
#         3. 除非还能被 400 整除     -> 又是闰年（如 2000）
#
#     例：is_leap(2024) -> True    is_leap(2023) -> False
#         is_leap(1900) -> False   is_leap(2000) -> True
#
#     提示：
#       - "能被 n 整除"怎么用求余表达？
#       - 把三条规则翻译成逻辑表达式；写完想一想 and 比 or 优先，需不需要括号？
#     """
#     raise NotImplementedError("练习1 还没写")
def is_leap(year):
    return year%4==0 and year%100!=0 or year%400==0


# ============================================================
# 练习 2（必做）：成绩等级  —— if / elif 链 + 边界
# ============================================================
# def grade(score):
#     """按分数返回等级字符串，分数越界返回 "无效成绩"。
#
#     90 及以上            -> "A"
#     80 ~ 90（不含 90）    -> "B"
#     70 ~ 80（不含 80）    -> "C"
#     60 ~ 70（不含 70）    -> "D"
#     60 以下              -> "E"
#     score < 0 或 > 100   -> "无效成绩"
#
#     例：grade(95) -> "A"     grade(89.5) -> "B"
#         grade(60) -> "D"     grade(59.9) -> "E"
#         grade(-1) -> "无效成绩"
#
#     提示：
#       - 先处理不合法的分数，再按从高到低的顺序往下走
#       - 想一想边界值（60、89.5、负数、101）分别该落在哪
#       - 判断范围时注意 <= 和 < 的选择
#     """
#     raise NotImplementedError("练习2 还没写")
def grade(score):
   if score <0 or score >100:
    return "无效成绩"
   elif score >=90:
       return "A"
   elif score >=80:
       return "B"
   elif score >= 70:
       return "C"
   elif score >= 60:
       return "D"
   else:
       return "E"



# ============================================================
# 练习 3（必做）：登录校验  —— 嵌套 if（今天的主菜）
# ============================================================
# def login(username, password, code_ok):
#     """模拟登录校验，返回一条结果字符串。
#
#     参数：username 账号 / password 密码 / code_ok 验证码是否正确（True 或 False）
#
#     校验顺序（必须按这个顺序，顺序错了结果就不一样）：
#         1. 验证码不对（code_ok 为 False）        -> "验证码错误"
#         2. 账号或密码是空字符串                   -> "账号或密码不能为空"
#         3. 账号不是 "admin"                      -> "账号不存在"
#         4. 密码不是 "123456"                     -> "密码错误"
#         5. 以上全过                              -> "登录成功"
#
#     例：login("admin", "123456", True)  -> "登录成功"
#         login("admin", "000000", True)  -> "密码错误"
#         login("root",  "123456", True)  -> "账号不存在"
#         login("root",  "123456", False) -> "验证码错误"   # 验证码先挡，轮不到"账号不存在"
#
#     要求：这一题必须用"嵌套 if"写（else 里面再写 if），不要用 elif 平铺。
#           写完对照着看一下：同样的逻辑用 elif 平铺会短多少？为什么工程上两种都有人用？
#
#     提示：
#       - 空字符串在 Python 里怎样判断真假？想一想 not 的作用
#       - 嵌套写起来会往右缩很多，这就是"缩进地狱"，注意每层 4 个空格、别手抖
#     """
#     raise NotImplementedError("练习3 还没写")
def login(username, password, code_ok):
    if not code_ok:
        return "验证码错误"
    if not username  or not password :
        return "账号或密码不能为空"
    if username != "admin":
        return "账号不存在"
    if  password != "123456":
        return "密码错误"
    else:
        return "登录成功"


# ============================================================
# 练习 4（必做）：计算器  —— 算术运算符 + 异常分支
# ============================================================
# def calc(a, b, op):
#     """四则运算，正常返回数字，出问题返回提示字符串。
#
#     op 取值："+"  "-"  "*"  "/"
#     "/" 且 b == 0        -> "除数不能为0"
#     op 不是上面四个之一   -> "不支持的运算符"
#
#     例：calc(7, 2, "+") -> 9          calc(7, 2, "/") -> 3.5
#         calc(1, 0, "/") -> "除数不能为0"
#         calc(1, 2, "%") -> "不支持的运算符"
#
#     提示：
#       - 一个函数既能返回数字又能返回字符串，这是 Python 的动态类型。
#         能用，但工程上不推荐：调用方拿到结果，先得判断"这是结果还是错误提示"。
#         想清楚这点，后面写接口自动化断言时你会感谢自己。
#       - 除零要判断在除法之前，不要等它自己报错
#     """
#     raise NotImplementedError("练习4 还没写")
def calc(a, b, op):
    if op not in ["+" , "-"  ,"*" , "/"]:
        return "不支持的运算符"
    else:
        if op=="+":
            return a+b
        elif op=="-":
            return a-b
        elif op=="*":
            return a*b
        elif op =="/" and b==0:
            return "除数不能为0"
        else:
            return a / b


# ============================================================
# 练习 5（必做）：负数的 // 和 %  —— 一行代码，90% 的人会算错
# ============================================================
# def div_mod(a, b):
#     """用 // 和 % 求 a 除以 b 的商和余数，返回 (商, 余数)。
#
#     例：div_mod(7, 2)   -> (3, 1)
#         div_mod(-7, 2)  -> (-4, 1)     # 注意：不是 (-3, -1)
#         div_mod(7, -2)  -> (-4, -1)
#         div_mod(-7, -2) -> (3, -1)
# 在
#     要求：先别运行，把上面 4 个结果自己算一遍写进注释，再跑自检对答案。
#
#     提示：Python 的 // 是"向下取整"，不是"截断取整"（C / Java 那种）。
#           % 的符号跟除数走。这两条面试经常拿来问。
#     """
#     raise NotImplementedError("练习5 还没写")
def div_mod(a, b):
    return (a//b,a%b)
# ============================================================
# 选做：三角形类型  —— 嵌套 + 判断顺序
# ============================================================
# def triangle_type(a, b, c):
#     """判断三角形类型，返回下面五种字符串之一。三条边都是正整数。
#
#     "不能构成三角形" / "等边三角形" / "等腰三角形" / "直角三角形" / "普通三角形"
#
#     判断顺序（按这个顺序，先命中先返回）：
#         1. 不能构成：任意两边之和必须"大于"第三边（等于也不行，如 1 + 2 = 3）
#         2. 三条边都相等     -> 等边
#         3. 有两条边相等     -> 等腰
#         4. 满足勾股定理     -> 直角
#         5. 其余            -> 普通
#
#     例：triangle_type(3, 4, 5) -> "直角三角形"
#         triangle_type(5, 5, 5) -> "等边三角形"
#         triangle_type(5, 5, 8) -> "等腰三角形"
#         triangle_type(2, 3, 4) -> "普通三角形"
#         triangle_type(1, 2, 3) -> "不能构成三角形"
#
#     提示：
#       - "任意两边之和大于第三边"怎样用最少的比较表达出来？
#       - 直角三角形可以用勾股定理判断，注意避免开根号带来的浮点误差
#       - 想一想先取最大边之后，比较可以怎么简化
#     """
#     raise NotImplementedError("选做题 还没写")
def triangle_type(a, b, c):
    if a+b<=c or  a+c<=b or c+b<=a:
        return "不能构成三角形"
    if a==b and b==c :
        return "等边三角形"
    if a==b or b==c or a==c:
        return "等腰三角形"
    if a*a + b*b == c*c  or  c*c+ b*b == a*a or a*a +  c*c ==b*b :
        return "直角三角形"
    else:
        return "普通三角形"


# ============================================================
# 短路演示（不用改，直接跑，看懂就赢一半）
# ============================================================
def demo_short_circuit():
    """演示 and / or 的短路：右边的代码不一定会被执行。"""

    def boom():
        print("      >>> boom() 被执行了")
        return True

    print("\n" + "=" * 52)
    print("短路演示：and / or 的右边，不一定执行")
    print("=" * 52)
    print("1) False and boom() ->", False and boom())
    print("2) True  or  boom() ->", True or boom())
    print("3) True  and boom() ->", True and boom())
    print("4) False or  boom() ->", False or boom())
    print("-" * 52)
    print("1) 和 2) 没有出现 >>> 说明右边压根没执行。")
    print("所以 name != '' and name[0] == 'a' 不会因为空字符串下标越界。")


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
    print("Day 2 自检")
    print("=" * 52)

    must = [
        _safe("1 闰年 2024", lambda: is_leap(2024), True),
        _safe("1 闰年 2023", lambda: is_leap(2023), False),
        _safe("1 闰年 1900", lambda: is_leap(1900), False),
        _safe("1 闰年 2000", lambda: is_leap(2000), True),

        _safe("2 成绩 95", lambda: grade(95), "A"),
        _safe("2 成绩 89.5", lambda: grade(89.5), "B"),
        _safe("2 成绩 60", lambda: grade(60), "D"),
        _safe("2 成绩 59.9", lambda: grade(59.9), "E"),
        _safe("2 成绩 -1（越界）", lambda: grade(-1), "无效成绩"),

        _safe("3 登录 全对", lambda: login("admin", "123456", True), "登录成功"),
        _safe("3 登录 密码错", lambda: login("admin", "000000", True), "密码错误"),
        _safe("3 登录 账号不存在", lambda: login("root", "123456", True), "账号不存在"),
        _safe("3 登录 账号为空", lambda: login("", "123456", True), "账号或密码不能为空"),
        _safe("3 登录 验证码优先", lambda: login("root", "123456", False), "验证码错误"),

        _safe("4 计算 7+2", lambda: calc(7, 2, "+"), 9),
        _safe("4 计算 7-2", lambda: calc(7, 2, "-"), 5),
        _safe("4 计算 7*2", lambda: calc(7, 2, "*"), 14),
        _safe("4 计算 7/2", lambda: calc(7, 2, "/"), 3.5),
        _safe("4 计算 除零", lambda: calc(1, 0, "/"), "除数不能为0"),
        _safe("4 计算 非法运算符", lambda: calc(1, 2, "%"), "不支持的运算符"),

        _safe("5 整除 7,2", lambda: div_mod(7, 2), (3, 1)),
        _safe("5 整除 -7,2", lambda: div_mod(-7, 2), (-4, 1)),
        _safe("5 整除 7,-2", lambda: div_mod(7, -2), (-4, -1)),
        _safe("5 整除 -7,-2", lambda: div_mod(-7, -2), (3, -1)),
    ]

    done = sum(must)
    print("-" * 52)
    print(f"必做 5 题完成进度：{done} / {len(must)}")

    bonus = [
        _safe("选做 3,4,5 直角", lambda: triangle_type(3, 4, 5), "直角三角形"),
        _safe("选做 5,5,5 等边", lambda: triangle_type(5, 5, 5), "等边三角形"),
        _safe("选做 5,5,8 等腰", lambda: triangle_type(5, 5, 8), "等腰三角形"),
        _safe("选做 2,3,4 普通", lambda: triangle_type(2, 3, 4), "普通三角形"),
        _safe("选做 1,2,3 不成立", lambda: triangle_type(1, 2, 3), "不能构成三角形"),
    ]
    done_bonus = sum(bonus)
    print(f"选做完成进度：{done_bonus} / {len(bonus)}")

    if done == len(must):
        print("\n🎉 必做 5 题全部通过，Day 2 达标！")
        print("别忘了最后一步：能口述就说一遍——")
        print("  ① if / elif / else 的执行顺序 ② and / or 短路会带来什么坑 ③ 负数 // 和 % 怎么算")
        demo_short_circuit()
    else:
        print("\n按 1 → 2 → 3 → 4 → 5 的顺序做，别跳。卡在哪一题就把那题的报错发我。")

    return done == len(must)


if __name__ == "__main__":
    self_check()
