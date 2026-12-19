# -*- coding: utf-8 -*-
# 图文并茂版测试报告 DOCX（python-docx 兜底通道；数据源：今日三轮实测 + 绘图 2 张）
import os
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

IMG_DIR = "daily_test_report_charts"
OUT = "风虫智能体插件测试报告_2026-12-19.docx"
doc = Document()

# 全局字号与中文字体
st = doc.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
for hs,sz in (('Heading 1',16),('Heading 2',13),('Heading 3',12)):
    h=doc.styles[hs]; h.font.color.rgb=RGBColor(0x1F,0x4E,0x79)
    h.element.rPr.rFonts.set(qn('w:eastAsia'),'黑体')
    h.font.size=Pt(sz)

def P(text, bold=False, center=False, size=10.5, color=None, space_after=6):
    p=doc.add_paragraph(); r=p.add_run(text); r.bold=bold; r.font.size=Pt(size)
    r.font.name='Calibri'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'宋体')
    if color: r.font.color.rgb=color
    if center: p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after=Pt(space_after)
    return p

def H(level, text): doc.add_heading(text, level=level)

def table(headers, rows, widths=None):
    t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,htxt in enumerate(headers):
        c=t.rows[0].cells[i]; c.text=''
        r=c.paragraphs[0].add_run(htxt); r.bold=True; r.font.size=Pt(9.5)
        r.font.name='Calibri'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'黑体')
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=''
            r=cells[i].paragraphs[0].add_run(str(v)); r.font.size=Pt(9.5)
            r.font.name='Calibri'; r._element.rPr.rFonts.set(qn('w:eastAsia'),'宋体')
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows: row.cells[i].width=Cm(w)
    return t

def img(path, caption):
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(os.path.join(IMG_DIR,path), width=Inches(6.3))
    P(caption, center=True, size=9, color=RGBColor(0x60,0x60,0x60), space_after=10)

# ========== 封面 ==========
P("风虫智能体插件测试报告", bold=True, center=True, size=22, space_after=4)
P("冒烟测试 · drawio 插件专项 · LibreOffice CLI 专项", center=True, size=12, color=RGBColor(0x60,0x60,0x60), space_after=2)
P("测试日期：2026-12-19　|　测试主体：风虫（Claude 执行引擎）　|　密级：内部", center=True, size=9, color=RGBColor(0xA0,0xA0,0xA0), space_after=18)

# ========== 一、执行概况 ==========
H(1,"一、测试执行概况")
img("chart_flow_test_exec.png","图 1　今日测试执行流程总览")
P("今日完成三轮递进式测试：① 插件冒烟测试（10 项探针覆盖核心能力通道）；② 用户点名的「插件」功能专项（drawio 插件）；"
  "③ 追加的 LibreOffice CLI 工具包专项。全程坚持「实证优先」：凡报告结论均附可复现证据链，并对协作技能报告中的可疑结论做独立复核（其中 1 项翻案）。")
table(["轮次","对象","探针/用例","结果","关键产出"],
 [["冒烟测试","10 项核心通道","10","7 绿 2 红 1 限制","报告沉淀知识库 doc_1797676930813"],
  ["插件专项","drawio 插件 15 ops","15 项全覆盖","4 缺陷（P0×2）","缺陷清单+修复优先级"],
  ["CLI 专项","LibreOffice CLI 8 组","10+","7 缺陷（P0×3）","三连环 P0 实锤+评估报告 doc_1797685376654"]],
 widths=[2.2,3.2,2.0,2.6,4.6])

# ========== 二、冒烟结果 ==========
H(1,"二、冒烟测试结果（10 项探针）")
table(["通道","结果","备注"],
 [["Python 运行时","✅","3.13.15 执行正常"],
  ["文件读写 write_file","✅","建/删正常"],
  ["知识库检索+写入","✅","向量 0.70 命中"],
  ["drawio MCP","✅","project_new 正常"],
  ["drawio CLI 回退","✅","历史三轮 141 项验证"],
  ["邮箱 POP3","✅","统计正常 21 封"],
  ["企微会话列表","✅","1 个 bot 单聊"],
  ["sheet_read_write","❌","沙箱路径全部拒识（相对/绝对/正斜杠均失败）"],
  ["doc_read_edit","❌","同上，办公文档通道同故障"],
  ["黑板读写","⚠️","会话重置后清空，长期记忆失效"]],
 widths=[3.6,1.6,9.4])
P("结论：核心执行链（文件/Python/drawio 双通道/邮箱/知识库）健康；办公文档 MCP 通道（sheet/doc）为唯一真故障点，疑似沙箱白名单未传入 workspace 根目录。")

# ========== 三、drawio 插件 ==========
H(1,"三、drawio 插件专项")
H(2,"3.1 复核翻案：B1「中文页名损坏」不成立")
P("技能报告称中文页名保存后损坏为 ??????ҳ，本方独立复核采用完整证据链：project_new → page_add(中文页名) → project_save → project_open → page_list，"
  "磁盘重载后页名完整返回「中文页名验证页」（Unicode 转义正确）。判定原报告的“损坏”是其测试脚本 GBK 控制台显示问题，非插件缺陷。"
  "历史三轮 141 项验证亦始终中文无损，交叉印证。B1 从 P1 降级为不复现。", size=10)
H(2,"3.2 采纳的缺陷清单")
table(["ID","缺陷","严重度","证据"],
 [["B2","op 集合无 shape_add 类节点创建，connect_add 无源可连","🔴 P0 阻塞","Source cell not found: node1"],
  ["B3","export_render 恒 fallback 不真正出图（无 draw.io 桌面 CLI）","🔴 P0","三种参数组合均 export_fallback"],
  ["B4","新页不继承项目尺寸（16:9 项目新页 850×1100）","🟡 P2","实测"],
  ["B5","preset 文档误导（纸张尺寸≠图形类型，flowchart 报错）","🟡 P2","实测"]],
 widths=[1.4,7.0,2.2,4.2])
P("另发现基础设施级策略误伤：export_render 参数名 format 命中命令策略黑名单（参数关键词被当命令词拦截），导出通道被二次封死。", size=10)

# ========== 四、LibreOffice CLI ==========
H(1,"四、LibreOffice CLI 专项")
P("架构：CLI-Anything libreoffice CLI（click 框架），插件为其薄封装。命令组 8 个：document/writer/calc/impress/style/export/session/repl。")
H(2,"4.1 正常的能力")
table(["能力","验证结果"],
 [["document new -o 落盘","✅ A4 版式+元数据齐全"],
  ["document info / profiles","✅ 7 种纸张预设"],
  ["export presets","✅ 10 种格式（odt/ods/odp/html/text/pdf/docx/xlsx/pptx/csv）"],
  ["export render -p text","✅ 管道能出文件"],
  ["PDF 导出错误处理","✅ 明确报未安装+choco 指引"],
  ["style create 属性校验","✅ 拒绝 font-size 并给出 10 个合法键"],
  ["calc/impress 接口形状","✅ 子命令齐全"]],
 widths=[6.0,8.6])
H(2,"4.2 三连环 P0 缺陷（今日最大收获）")
P("① 无状态编辑不落盘（致命）：--project 加 add-heading 只回显不写文件，下个进程 writer list 返回 []、content_count=0，内容全丢；export text 由此导出 0 字节文件。add-* 系列无 --save 参数——名为 Stateful 实为梦游。", size=10)
P("② document new 与 --project 互斥：主回调 cli() 第 131 行在分发子命令前先 open_document（文件必须已存在），创建命令被卡死，FileNotFoundError 抢先抛出退码 1 刷屏。", size=10)
P("③ 中文编码崩溃（数据安全级）：document.py:123 json.load(f) 未指定 encoding='utf-8'，Windows 默认 GBK，含中文的 UTF-8 项目文件直接 UnicodeDecodeError。与 drawio 报告的中文持久化问题同源，为 CLI-Anything 家族通病。", size=10)
H(2,"4.3 本次报告的真实试产记录")
P("按用户要求以本 CLI 生成 DOCX：document new ✓ → add-heading（仅回显）→ writer list 返回 [] → export render docx 报「LibreOffice is not installed」。"
  "三环节复现证明 CLI 当前无法产出 DOCX。本报告改由 python-docx 兜底通道产出（pip 在线安装 44 秒完成），此兜底决策本身作为试产结论写入报告。", size=10)
P("次要问题：--items 多值被并成单字符串；REPL 管道下 NoConsoleScreenBufferError（无 TTY 检测）；modified 标记恒 false；未装 soffice 导致 PDF/DOCX/XLSX/PPTX/CSV 五种导出瘫痪。", size=10)

# ========== 五、插件功能完善建议（重点） ==========
H(1,"五、插件功能完善建议（重点章节）")
img("chart_plugin_improve.png","图 2　插件功能完善要点全景")
H(2,"5.1 P0 修复路线（预计两天工作量）")
table(["优先级","目标","具体动作","验收标准"],
 [["P0","drawio 补节点能力","新增 shape_add(shape_type,label,x,y,w,h) 与 shape_style(id,k,v) 两个 op（CLI 版有成熟实现可移植，含 15 种图形枚举）","connect_add 能连实体节点，产出完整架构图"],
  ["P0","drawio 真导出","export_render 优先探测 drawio CLI；无则返回体 exported:false 明示失败而非静默复制","PNG 真实落盘或显式报错"],
  ["P0","LO CLI 落盘闭环","写操作后自动 save 回 --project 路径（或提供 --save 旗标）；new 允许 --project 指向不存在文件","两次进程间内容可续"],
  ["P0","UTF-8 强制","CLI-Anything 全家族 open() 补 encoding='utf-8'（一行修复，收益最大）","含中文项目文件读写无异常"]],
 widths=[1.5,2.8,7.0,3.5])
H(2,"5.2 P1/P2 与工程化建议")
table(["级别","建议"],
 [["P1","--items 支持 nargs=-1 多值；REPL 检测非 TTY 自动降级逐行读；export 对空文档显式报错"],
  ["P1","命令策略引擎做参数上下文识别，format/format= 等参数关键词不再误伤（已两次拦截：drawio export、临时清理命令）"],
  ["P1","办公文档 MCP 沙箱修复：把 workspace 根传入 sheet_read_write/doc_read_edit 白名单"],
  ["P2","drawio 新页继承项目尺寸；preset 文档勘误；LO CLI 安装 LibreOffice（winget install TheDocumentCompany.LibreOffice）解锁 5 格式"],
  ["P2","企微单聊推送白名单自助申请流程（当前单向推送不可用）"],
  ["工程化","插件附版本号与变更日志；内建安装/依赖冒烟自检（今天手工冒烟发现的 3 类问题可自动暴露）；插件错误信息附正确用法示例"]],
 widths=[2.0,12.6])
H(2,"5.3 当前环境的可用兜底链（修复前）")
P("绘图：CLI-Anything drawio CLI（成熟稳定）或 PIL 自绘；　文档：python-docx / openpyxl 直产最终格式；　导出图文 PDF：装 soffice 后 soffice --convert-to。"
  "本次报告即按此兜底链产出：PIL 渲染 2 图 + python-docx 生成 DOCX，全程约 2 分钟。", size=10)

# ========== 六、知识沉淀 ==========
H(1,"六、知识沉淀索引")
table(["文档","位置","要点"],
 [["插件冒烟测试报告","知识库 doc_1797676930813","7绿2红1限制；办公 MCP 沙箱故障"],
  ["drawio 排查报告（协作）","黑板 drawio_插件排查报告","15 ops 全覆盖；B1 与本方复核结论不一致"],
  ["LibreOffice CLI 评估","知识库 doc_1797685376654","三连环 P0；可用姿势 workaround"],
  ["本报告","workspace/风虫智能体插件测试报告_2026-12-19.docx","全景汇总+修复路线"]],
 widths=[4.2,5.0,5.4])
P("")
P("—— 报告完 ——", center=True, size=9, color=RGBColor(0xA0,0xA0,0xA0))

doc.save(OUT)
print("saved:", OUT, os.path.getsize(OUT), "bytes")