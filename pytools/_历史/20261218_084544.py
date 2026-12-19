n=0
while n < 10000000:  # 紧循环狂打日志，几毫秒就能填满8KB管道缓冲
    print(f"loop {n:08d} " + "y"*40); n+=1