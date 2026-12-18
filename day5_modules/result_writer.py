# Day 5 模块拆分 demo：把结果写进 result.txt（已写好，只用最基础的 open 写文件）
from pathlib import Path

DEFAULT_PATH = Path(__file__).with_name("result.txt")


def write_result(lines, path=DEFAULT_PATH):
    """把 lines 逐行写入文件（覆盖旧内容），返回写入的行数。"""
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    return len(lines)
