import json,io,os
p=r"D:\C++\风虫智体\workspace\pytools\_历史\20261218_110344.py"
print("=== 归档文件内容 ===")
print(open(p,encoding="utf-8",errors="replace").read())
print("=== 索引末尾3条 ===")
idx=r"D:\C++\风虫智体\workspace\pytools\_历史\索引.jsonl"
lines=open(idx,encoding="utf-8").read().strip().splitlines()
for l in lines[-3:]:
    d=json.loads(l)
    print(d.get("时间"),"|",d.get("来源"),"|",d.get("脚本",d.get("全量输出文件","")))
