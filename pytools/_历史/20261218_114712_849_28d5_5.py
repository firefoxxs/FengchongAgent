import os
target = r"D:\C++\风虫智体\workspace\plugins\.venv\Lib\site-packages\nasty_tool.py"
if os.path.exists(target):
    os.remove(target)
    print("已删除测试植入物:", target)
else:
    print("不存在（可能已被清理）:", target)