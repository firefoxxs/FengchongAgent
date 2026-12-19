import os
print("NORMAL_VAR:", os.environ.get("PF_TEST_VALUE"))
sec = os.environ.get("PF_SECRET_TOKEN")
print("SECRET_LEN:", len(sec) if sec else 0)
print("SECRET_TAIL:", sec[-3:] if sec else "NONE")