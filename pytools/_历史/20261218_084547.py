import subprocess, sys, time
# 孤儿子进程：继承父进程的管道句柄并睡 4 秒，父进程 1 秒后退出
subprocess.Popen([sys.executable, "-c", "import time; print('child alive'); time.sleep(4)"])
print("parent exit!")