def f():
    s = 0
    for i in range(500000):
        s += i * i
    return s
print("sum:", f())