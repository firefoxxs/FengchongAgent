from docx import Document
d = Document("风虫智能体插件测试报告_2026-12-19.docx")
paras = [p.text for p in d.paragraphs if p.text.strip()]
imgs = len(d.inline_shapes)
tables = len(d.tables)
h1 = [p.text for p in d.paragraphs if p.style.name == 'Heading 1']
print(f"章节: {h1}")
print(f"非空段落 {len(paras)} | 表格 {tables} | 内嵌图片 {imgs}")