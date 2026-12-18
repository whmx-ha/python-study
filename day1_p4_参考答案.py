# ============================================================
# Day1 练习4 参考答案（用你自己的 // 和 % 写法）
# 对应题目：day1_python_basics.py 里的 rmb_upper
# 说明：前 8 行就是你写的那段，一个字没改。
# ============================================================

_DIGITS = "零壹贰叁肆伍陆柒捌玖"


def rmb_upper(amount):
    """金额 -> 中文大写，支持 0.01 ~ 99999.99。"""

    # ---------- 第 1 步：元 -> 分（你自己的写法）----------
    amount = round(amount * 100)
    wan  = amount // 1000000 % 10
    qian = amount // 100000  % 10     # 仟位
    bai  = amount // 10000   % 10     # 佰位
    shi  = amount // 1000    % 10     # 拾位
    ge   = amount // 100     % 10     # 个位
    jiao = amount // 10      % 10     # 角
    fen  = amount % 10                # 分

    # ---------- 第 2 步：拼汉字 ----------
    out = ""
    started = False     # 规则A：开口念了没有？没念之前遇到的 0 全扔
    zero = False        # 规则B：手里欠不欠一个"零"？连续 0 只补一个

    # 每一段的套路都一样：非零 -> 可能要还"零"，然后数字+单位；
    #                   为零 -> 没开口就跳，开过口就记一笔"欠零"

    # ---- 万 ----
    if wan == 0:
        if started:
            zero = True
    else:
        if zero:
            out += "零"
            zero = False
        out += _DIGITS[wan] + "万"
        started = True

    # ---- 仟 ----
    if qian == 0:
        if started:
            zero = True
    else:
        if zero:
            out += "零"
            zero = False
        out += _DIGITS[qian] + "仟"
        started = True

    # ---- 佰 ----
    if bai == 0:
        if started:
            zero = True
    else:
        if zero:
            out += "零"
            zero = False
        out += _DIGITS[bai] + "佰"
        started = True

    # ---- 拾 ----
    if shi == 0:
        if started:
            zero = True
    else:
        if zero:
            out += "零"
            zero = False
        out += _DIGITS[shi] + "拾"
        started = True

    # ---- 元（特殊：0 也可能要"元"，如 100.50）----
    if ge == 0:
        if started:
            zero = True
    else:
        if zero:
            out += "零"
            zero = False
        out += _DIGITS[ge]
        started = True
    if out:
        out += "元"          # "元"统一在这里补，不跟着数字走

    # ---------- 第 3 步：角、分（规则C）----------
    if jiao == 0 and fen == 0:                 # 没有角也没有分
        return out + "整" if out else "零元整"
    if jiao == 0:                              # 有分、没角：元和分之间补"零"
        if out:
            out += "零"
        return out + _DIGITS[fen] + "分"
    if zero:                                   # 角左边隔着零，如 1000.56
        out += "零"
    out += _DIGITS[jiao] + "角"
    if fen:
        out += _DIGITS[fen] + "分"
    return out


if __name__ == "__main__":
    cases = [
        (1234.56, "壹仟贰佰叁拾肆元伍角陆分"),
        (100.00, "壹佰元整"),
        (0.05, "伍分"),
        (1.05, "壹元零伍分"),
        (100.50, "壹佰元零伍角"),
        (1000.56, "壹仟元零伍角陆分"),
        (10.00, "壹拾元整"),
        (99999.99, "玖万玖仟玖佰玖拾玖元玖角玖分"),
        (0.00, "零元整"),
    ]
    for a, want in cases:
        got = rmb_upper(a)
        print(f"{'✅' if got == want else '❌'} {a:>10} -> {got}")
