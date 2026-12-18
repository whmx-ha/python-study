# ============================================================
# Day 5 作业：函数高级 + 匿名函数 + 引用
# 对应课程：1-23（引用的概念）、1-24（函数高级）、1-25（匿名函数）
# 用法：从上往下做。改完 Ctrl+S，再按 Ctrl+Shift+F10 跑当前文件。
# ============================================================


# ------------------------------------------------------------
# 练习 1（必做）：带默认值的参数
# ------------------------------------------------------------
# def greet(name, title="同学"):
#     """返回 "你好，<name><title>"。
#
#     例：greet("张三") -> "你好，张三同学"
#         greet("李四", "老师") -> "你好，李四老师"
#
#     提示：把几部分字符串用 f-string 拼起来；想一想参数默认值在不传时是什么效果。
#     """
#     raise NotImplementedError("练习1 还没写")
def greet(name, title="同学"):
    return f"你好，{name}{title}"

# ------------------------------------------------------------
# 练习 2（必做）：任意多个参数 *args
# ------------------------------------------------------------
# def total(*numbers):
#     """返回所有参数的和，没传参数返回 0。不许用 sum()。
#
#     例：total() -> 0
#         total(1, 2, 3) -> 6
#         total(5) -> 5
#
#     提示：体会 *args 收集到的参数在函数里是什么；用循环累加，注意没传参数时返回 0。
#     """
#     raise NotImplementedError("练习2 还没写")
def total(*numbers):
    count=0
    for n in numbers:
        count+= n
    return count

# ------------------------------------------------------------
# 练习 3（必做）：任意多个关键字参数 **kwargs
# ------------------------------------------------------------
# def make_user(name, **kwargs):
#     """返回 {"name": name, ...其余关键字参数}。
#
#     例：make_user("张三", age=20, role="test")
#            -> {"name": "张三", "age": 20, "role": "test"}
#         make_user("王五") -> {"name": "王五"}
#
#     提示：**kwargs 在函数里是什么？想办法把它和 name 一起变成一个字典。
#     """
#     raise NotImplementedError("练习3 还没写")
def make_user(name, **kwargs):
    us={"name": name}
    us.update(kwargs)
    return us

# ------------------------------------------------------------
# 练习 4（必做）：函数作为参数
# ------------------------------------------------------------
# def apply_func(func, value):
#     """把 value 传给 func 调用，返回 func 的结果。
#
#     例：apply_func(lambda x: x * 2, 5) -> 10
#         apply_func(len, [1, 2, 3]) -> 3
#
#     提示：func 在这里是一个函数对象，直接调用它，把 value 传进去。
#     """
#     raise NotImplementedError("练习4 还没写")
def apply_func(func, value):
    return func(value)

# ------------------------------------------------------------
# 练习 5（必做）：用 lambda 写计算器
# ------------------------------------------------------------
# def calc_lambda(a, b, op):
#     """四则运算计算器，用 lambda 存运算规则。
#
#     规则：
#       "+" "-" "*" "/" 正常计算并返回数字
#       op 不认识       -> 返回 "不支持的运算符"
#       "/" 且 b == 0   -> 返回 "除数不能为0"
#
#     例：calc_lambda(7, 2, "+") -> 9
#         calc_lambda(7, 2, "-") -> 5
#         calc_lambda(7, 2, "*") -> 14
#         calc_lambda(7, 2, "/") -> 3.5
#         calc_lambda(1, 0, "/") -> "除数不能为0"
#         calc_lambda(1, 2, "%") -> "不支持的运算符"
#
#     提示：
#       - 用 lambda 把四种运算存进一个字典当"查表"
#       - 先判断 op 是否认识，再处理除零，最后调用对应的函数
#     """
#     raise NotImplementedError("练习5 还没写")
def calc_lambda(a, b, op):
    ops={
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y,
    }
    if op not in ops:
        return "不支持的运算符"
    if op=="/" and b== 0:
        return "除数不能为0"
    return ops[op](a,b)

# ------------------------------------------------------------
# 练习 6（选做）：闭包
# ------------------------------------------------------------
def make_multiplier(n):
    """返回一个函数，调用它会把参数乘以 n。

    例：f = make_multiplier(3); f(4) -> 12
        make_multiplier(5)(-2) -> -10

    提示：返回的应该是一个函数而不是数字；想想什么语法能让内层函数记住参数 n。
    """
    raise NotImplementedError("练习6 还没写")


# ------------------------------------------------------------
# 演示：引用（可变 / 不可变）
# ------------------------------------------------------------
def demo():
    fn = lambda x: x * 2
    print("lambda: fn(3) =", fn(3))

    a = [1, 2, 3]
    b = a                       # 两个名字指向同一个列表
    b.append(4)
    print("引用：b = a 之后改 b，a 也变了 ->", a)

    c = [1, 2, 3]
    d = c.copy()                # 复制出一份新的
    d.append(4)
    print("拷贝：改 d，c 不变 ->", c, d)

    x = 1
    y = x
    y = 99
    print("不可变：改 y，x 不变 ->", x, y)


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
    print("Day 5 自检：函数高级 + lambda")
    print("=" * 52)

    passed = 0
    passed += _safe("练习1 greet('张三')", lambda: greet("张三"), "你好，张三同学")
    passed += _safe("练习1 greet('李四','老师')", lambda: greet("李四", "老师"), "你好，李四老师")

    passed += _safe("练习2 total()", lambda: total(), 0)
    passed += _safe("练习2 total(1,2,3)", lambda: total(1, 2, 3), 6)
    passed += _safe("练习2 total(5)", lambda: total(5), 5)

    passed += _safe("练习3 make_user 多个字段",
                    lambda: make_user("张三", age=20, role="test"),
                    {"name": "张三", "age": 20, "role": "test"})
    passed += _safe("练习3 make_user 只有 name",
                    lambda: make_user("王五"), {"name": "王五"})

    passed += _safe("练习4 apply_func(lambda x: x*2, 5)",
                    lambda: apply_func(lambda x: x * 2, 5), 10)
    passed += _safe("练习4 apply_func(len, [1,2,3])",
                    lambda: apply_func(len, [1, 2, 3]), 3)

    passed += _safe("练习5 calc_lambda 7+2", lambda: calc_lambda(7, 2, "+"), 9)
    passed += _safe("练习5 calc_lambda 7-2", lambda: calc_lambda(7, 2, "-"), 5)
    passed += _safe("练习5 calc_lambda 7*2", lambda: calc_lambda(7, 2, "*"), 14)
    passed += _safe("练习5 calc_lambda 7/2", lambda: calc_lambda(7, 2, "/"), 3.5)
    passed += _safe("练习5 calc_lambda 1/0",
                    lambda: calc_lambda(1, 0, "/"), "除数不能为0")
    passed += _safe("练习5 calc_lambda 1%2",
                    lambda: calc_lambda(1, 2, "%"), "不支持的运算符")

    print("-" * 52)
    print(f"必做部分：{passed} / 15")
    if passed == 15:
        print("🎉 必做全过，Day 5 函数部分达标！")
    else:
        print("还差一些，先挑最容易的写，跑通了再下一个。")

    print("-" * 52)
    e1 = _safe("练习6 make_multiplier(3)(4)",
               lambda: make_multiplier(3)(4), 12)
    e2 = _safe("练习6 make_multiplier(5)(-2)",
               lambda: make_multiplier(5)(-2), -10)
    print(f"选做部分：{'通过' if (e1 and e2) else '未完成（不影响达标）'}")


if __name__ == "__main__":
    demo()
    print()
    self_check()
