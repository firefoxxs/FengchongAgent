import os
p = "pytool_final_review_workspace_write.txt"
with open(p, "w", encoding="utf-8") as f:
    f.write("业务如常\n")
print("READBACK:", open(p, encoding="utf-8").read().strip(), flush=True)
os.remove(p)
print("WS_WRITE_OK", not os.path.exists(p), flush=True)