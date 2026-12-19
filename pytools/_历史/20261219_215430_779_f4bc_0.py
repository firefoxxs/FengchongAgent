# -*- coding: utf-8 -*-
# 渲染报告插图：图1 测试执行流程图 / 图2 插件功能完善要点（还原协作者 .drawio 设计，数据已校正为今日实测值）
from PIL import Image, ImageDraw, ImageFont
import os, math

OUT = "daily_test_report_charts"; os.makedirs(OUT, exist_ok=True)
_c={}
def F(size,bold=False):
    k=(size,bold)
    if k in _c: return _c[k]
    cands=([r"C:\Windows\Fonts\msyhbd.ttc"] if bold else [])+[r"C:\Windows\Fonts\msyh.ttc",r"C:\Windows\Fonts\simhei.ttf"]
    for fp in cands:
        try: f=ImageFont.truetype(fp,size); _c[k]=f; return f
        except Exception: pass
    f=ImageFont.load_default(); _c[k]=f; return f

def wrap(d,t,f,mw):
    ls=[];cur=""
    for ch in t:
        if d.textlength(cur+ch,font=f)>mw and cur: ls.append(cur);cur=ch
        else: cur+=ch
    if cur: ls.append(cur)
    return ls

def box(d,x,y,w,h,t,fill,stroke,bold=False,fs=13):
    d.rounded_rectangle([x,y,x+w,y+h],radius=8,fill=fill,outline=stroke,width=2)
    f=F(fs,bold); ls=[]
    for seg in t.split("\n"): ls+=wrap(d,seg,f,w-14) or [""]
    lh=fs+5;ty=y+(h-lh*len(ls))/2
    for ln in ls:
        lw=d.textlength(ln,font=f)
        d.text((x+(w-lw)/2,ty),ln,font=f,fill="#1a1a1a"); ty+=lh

def arrow(d,pts,color="#5a5a5a",w=2,dash=False):
    for i in range(len(pts)-1):
        x1,y1=pts[i];x2,y2=pts[i+1]; last=(i==len(pts)-2)
        if dash and last:
            L=math.hypot(x2-x1,y2-y1);n=max(2,int(L//12))
            for k in range(n):
                sx=x1+(x2-x1)*k/n;sy=y1+(y2-y1)*k/n
                ex=x1+(x2-x1)*(k+0.6)/n;ey=y1+(y2-y1)*(k+0.6)/n
                if k==n-1: ex,ey=x2,y2
                d.line([sx,sy,ex,ey],fill=color,width=w)
        else: d.line([x1,y1,x2,y2],fill=color,width=w)
    x2,y2=pts[-1];x1,y1=pts[-2];ang=math.atan2(y2-y1,x2-x1);ah=9
    for da in(2.65,-2.65): d.line([x2,y2,x2-ah*math.cos(ang-da),y2-ah*math.sin(ang-da)],fill=color,width=w)

# ============ 图1：今日测试执行流程 ============
img=Image.new("RGB",(1280,720),"white");d=ImageDraw.Draw(img)
t="今日测试执行流程总览（2026-12-19）"
tf=F(22,True);d.text(((1280-d.textlength(t,font=tf))/2,15),t,font=tf,fill="#111111")
box(d,60,110,170,56,"开始：拉取今日\n测试计划","#d5e8d4","#82b366")
box(d,270,110,190,56,"冒烟测试 10 探针\n7 绿 2 红 1 限制","#dae8fc","#6c8ebf")
box(d,500,110,220,56,"插件专项：drawio +\nLibreOffice CLI","#ffe6cc","#d79b00",bold=True,fs=14)
box(d,760,110,190,56,"缺陷检出\nP0×6 一般×7","#f8cecc","#b85450")
box(d,60,260,190,56,"缺陷登记\n沉淀知识库","#fff2cc","#d6b656")
box(d,290,260,220,56,"LibreOffice CLI\n试产 DOCX 报告","#e1d5e7","#9673a6")
box(d,560,260,200,56,"python-docx 兜底\n交付图文报告","#d5e8d4","#82b366")
box(d,800,250,230,76,"冒烟 7/10 绿｜drawio 4 缺陷\nLO CLI 7 缺陷｜报告归档","#f5f5f5","#999999",fs=12)
arrow(d,[(230,138),(270,138)]); arrow(d,[(460,138),(500,138)]); arrow(d,[(720,138),(760,138)])
arrow(d,[(855,166),(855,213),(155,213),(155,260)])
d.rectangle([380,196,500,216],fill="white");f11=F(11)
d.text((390,199),"登记归档",font=f11,fill="#333333")
arrow(d,[(250,288),(290,288)]); arrow(d,[(510,288),(560,288)]); arrow(d,[(760,288),(800,288)],dash=True)
img.save(OUT+"/chart_flow_test_exec.png")

# ============ 图2：插件功能完善要点 ============
img2=Image.new("RGB",(1280,720),"white");d2=ImageDraw.Draw(img2)
t2="插件功能完善要点（2026-12-19 实测发现）"
f22=F(22,True);d2.text(((1280-d2.textlength(t2,font=f22))/2,15),t2,font=f22,fill="#111111")
box(d2,480,300,320,100,"插件功能完善要点\n（今日实测缺陷汇总）","#ffe6cc","#d79b00",bold=True,fs=16)
box(d2,60,70,320,64,"一致性：preset/参数文档与实现脱节（B5、LO preset-info）","#dae8fc","#6c8ebf",fs=12)
box(d2,60,170,320,64,"能力缺口：drawio 无 shape_add（P0）；LO 编辑不落盘（P0）","#f8cecc","#b85450",bold=True,fs=12)
box(d2,60,270,320,64,"健壮性：UTF-8 未强制三处同源（P0）；沙箱路径拒识（P0）","#fff2cc","#d6b656",fs=12)
box(d2,60,370,320,64,"导出链：drawio 假导出（P0）；LO 依赖 soffice；策略误拦 format","#e1d5e7","#9673a6",fs=12)
box(d2,920,150,320,64,"流程补强：策略引擎参数上下文识别，企微白名单自助申请","#d5e8d4","#82b366",fs=12)
box(d2,920,340,320,64,"工程化：插件版本号+变更日志，内建安装/依赖冒烟自检","#d5e8d4","#82b366",fs=12)
for ty in (102,202,302,402): arrow(d2,[(480,330+int((ty-300)*0.2)),(380,ty)])
arrow(d2,[(800,330),(920,182)]); arrow(d2,[(800,375),(920,372)])
img2.save(OUT+"/chart_plugin_improve.png")
for n in os.listdir(OUT): print(n, os.path.getsize(OUT+"/"+n) if os.path.isfile(OUT+"/"+n) else "")