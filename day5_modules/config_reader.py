# Day 5 模块拆分 demo：读取 config.ini（已写好，只用最基础的 open 读文件）
from pathlib import Path

CONFIG_PATH = Path(__file__).with_name("config.ini")


def read_config(path=CONFIG_PATH):
    """读 config.ini，返回 {键: 值} 字典（值都是字符串）。"""
    result = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                key, value = line.split("=", 1)
                result[key.strip()] = value.strip()
    return result
