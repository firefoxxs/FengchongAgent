# 探测 venv 里已装了哪些常用库
import importlib.util as iu
libs = ["requests","pandas","numpy","openpyxl","PIL","matplotlib","bs4","lxml",
        "xlrd","xlwt","docx","pptx","pdfplumber","pypdf","httpx","aiohttp",
        "rich","psutil","yaml","toml","cryptography","sqlalchemy","pyecharts","jinja2","openai"]
have, miss = [], []
for l in libs:
    (have if iu.find_spec(l) else miss).append(l)
print("可用:", ", ".join(have) or "无")
print("缺失:", ", ".join(miss) or "无")