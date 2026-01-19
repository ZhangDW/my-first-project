import os  # 错误1：导入了 os 模块，但是后面根本没用到
import sys

def my_function():
    x=1     # 错误2：等号两边没有空格（PEP8规范要求有空格）
    print("Hello")

y == 2       # 错误3：文件末尾没有空行