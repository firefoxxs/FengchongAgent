import time
t0=time.time()
n=0
while time.time()-t0 < 8:
    print(f"line {n} at {time.time()-t0:.1f}s")
    time.sleep(0.5)
    n+=1
