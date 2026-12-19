import re, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

SVG = "FengchongAgent_Ready/CLI-Anything/drawio/agent-harness/test_flow_export.drawio"
tree = ET.parse(SVG)
root = tree.getroot()

cells = root.findall(".//mxCell")
cells = [c for c in cells]
# 取第一页(diagram)内容
diagram = root.find(".//diagram")
model = diagram.find(".//mxGraphModel")
groot = model.find("root")
cells = groot.findall("mxCell")

fonts = {}
def F(sz):
    if sz not in fonts:
        for p in ["C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"]:
            try:
                fonts[sz] = ImageFont.truetype(p, sz); break
            except: pass
    return fonts.get(sz, ImageFont.load_default())

S = 1.0
W, H = 1100, 580
img = Image.new("RGB", (W, H), "#ffffff")
d = ImageDraw.Draw(img)

def fcol(style, default="#ffffff"):
    m = re.search(r"fillColor=(#\w+)", style)
    return m.group(1) if m else default

def parse(c):
    st = c.get("style", "")
    g = c.find("mxGeometry")
    if g is None: return None
    return dict(
        val=c.get("value", ""), style=st,
        x=float(g.get("x", 0)), y=float(g.get("y", 0)),
        w=float(g.get("width", 80)), h=float(g.get("height", 40)),
        vid=c.get("vertex") == "1"
    )

verts = [parse(c) for c in cells if c.get("vertex") == "1"]
edges = [c for c in cells if c.get("edge") == "1"]
idmap = {c.get("id"): c for c in cells}

# 连接线
for e in edges:
    src = idmap.get(e.get("source")); tgt = idmap.get(e.get("target"))
    if not src or not tgt or src is tgt: continue
    def ctr(c):
        g = c.find("mxGeometry")
        return (float(g.get("x",0))+float(g.get("width",0))/2, float(g.get("y",0))+float(g.get("height",0))/2)
    p1, p2 = ctr(src), ctr(tgt)
    d.line([p1, p2], fill="#666666", width=2, joint="curve")
    # 箭头头部
    import math
    ang = math.atan2(p2[1]-p1[1], p2[0]-p1[0])
    al = 10
    d.line([p2,(p2[0]-al*math.cos(ang-0.5), p2[1]-al*math.sin(ang-0.5))], fill="#666666", width=2)
    d.line([p2,(p2[0]-al*math.cos(ang+0.5), p2[1]-al*math.sin(ang+0.0-0.0))], fill="#666666", width=2)
    v = e.get("value", "")
    if v:
        mx, my = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
        f = F(13)
        bb = d.textbbox((0,0), v, font=f)
        d.rectangle([mx-24,my-11,mx+24,my+11], fill="#ffffff")
        d.text((mx-(bb[2]-bb[0])/2, my-8), v, fill="#333", font=f)

# 图形
for v in verts:
    if not v: continue
    st = v["style"]; val = v["val"]
    x,y,w,h = v["x"]*S, v["y"]*S, v["w"]*S, v["h"]*S
    # 蝴蝶结/菱形
    if "rhombus" in st:
        d.polygon([(x+w/2,y),(x+w,y+h/2),(x+w/2,y+h),(x,y+h/2)], fill=fcol(st), outline="#444")
    elif "shape=cloud" in st:
        d.ellipse([x,y,x+w,y+h], fill=fcol(st,"#f0f0f0"), outline="#444")
    elif "cylinder" in st:
        d.ellipse([x,y,x+w,y+30], fill=fcol(st), outline="#444")
        d.rectangle([x,y+15,x+w,y+h-15], fill=fcol(st))
        d.ellipse([x,y+h-30,x+w,y+h], fill=fcol(st), outline="#444")
    elif "shape=note" in st:
        ox = 18
        d.polygon([(x,y),(x+w-ox,y),(x+w,y+ox),(x+w,y+h),(x,y+h)], fill=fcol(st,"#ffffcc"), outline="#444", width=1)
        d.line([(x+w-ox,y),(x+w-ox,y+ox),(x+w,y+ox)], fill="#444", width=1)
    elif "shape=mxgraph.basic.person" in st or "actor" in st:
        d.ellipse([x+w*0.28,y,x+w*0.72,y+h*0.4], fill=fcol(st,"#dae8fc"), outline="#444")
        d.polygon([(x,y+h),(x+w/2,y+h*0.35),(x+w,y+h)], fill=fcol(st,"#dae8fc"), outline="#444")
    elif "text;" in st:
        # 标题文字
        pass
    else:
        d.rectangle([x,y,x+w,y+h], fill=fcol(st,"#dae8fc"), outline="#444")
    if val:
        f = F(14)
        bb = d.textbbox((0,0), val, font=f)
        tw, th = bb[2]-bb[0], bb[3]-bb[1]
        col = "#333333" if "text;" in st else "#111111"
        sz = 20 if "text;" in st else 14
        f = F(sz)
        if "text;" in st:
            d.text((x+ (w-tw)/2, y+2), val, fill="#222", font=f)
        else:
            d.text((x+(w-tw)/2, y+(h-th)/2-4), val, fill=col, font=f)

img.save("FengchongAgent_Ready/CLI-Anything/drawio/agent-harness/preview_p1.png")
print("saved preview_p1.png", img.size)