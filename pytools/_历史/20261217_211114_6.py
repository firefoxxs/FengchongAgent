import sys, os
print("argv:", sys.argv)
print("cwd:", os.getcwd())
os.makedirs("test_out", exist_ok=True)
with open(os.path.join("test_out", "hi.txt"), "w", encoding="utf-8") as f:
    f.write("写入成功测试")
print("文件已写到:", os.path.abspath(os.path.join("test_out", "hi.txt")))
print("文件存在:", os.path.exists("test_out/hi.txt"))