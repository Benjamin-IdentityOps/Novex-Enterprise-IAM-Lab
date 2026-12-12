from html import escape as e
from pathlib import Path
import xml.etree.ElementTree as ET
from models import VIEWS, STATUS, EMPLOYEES

ROOT = Path(__file__).resolve().parents[1]
ICONS = {
 "people":"M8 7a3 3 0 1 0 6 0a3 3 0 1 0-6 0M4 20v-2q0-4 7-4t7 4v2M18 4a3 3 0 0 1 0 6m2 4q3 1 3 4v2",
 "network":"M12 7v5m-7 4v-4h14v4M9 2h6v5H9zm-7 14h6v5H2zm14 0h6v5h-6z",
 "ticket":"M3 5h18v4a3 3 0 0 0 0 6v4H3v-4a3 3 0 0 0 0-6zm10 3v1m0 2v2m0 2v1",
 "server":"M3 4h18v6H3zm0 10h18v6H3zM6 7h1m-1 10h1m5-10h6m-6 10h6",
 "shield":"M12 2l8 3v6c0 6-4 9-8 11-4-2-8-5-8-11V5zm-4 10 3 3 5-6",
 "key":"M13 10a5 5 0 1 0-3-3l-8 8v4h4v-3h3v-3z",
 "device":"M5 4h14v12H5zM5 16l-3 4h20l-3-4",
 "mobile":"M8 2h8q2 0 2 2v16q0 2-2 2H8q-2 0-2-2V4q0-2 2-2zm2 17h4",
 "app":"M3 4h18v16H3zm0 5h18m-14 5h4m2 0h4",
}
CW, CH = 282, 88
ICON_COLORS = {
    "people": ("#1b6493","#e4f1fa"), "network": ("#197b8d","#e0f3f6"),
    "ticket": ("#2268b1","#e7f1fc"), "server": ("#445da3","#e9edfa"),
    "shield": ("#226758","#e2f2ee"), "key": ("#974b15","#fff0df"),
    "device": ("#245d85","#e6f2f9"), "mobile": ("#6e459c","#f0eafb"),
    "app": ("#4e548f","#edeefa"),
}

def write(path, value):
    (ROOT / path).write_text(value, encoding="utf-8")

def coord(i):
    row, col = divmod(i-1,3)
    return 40+339*col, 131+165*row

def icon(kind,size=24):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="{ICONS[kind]}" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def txt(x,y,s,size=16,color="#16344b",weight=400,anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{e(s)}</text>'

def render_svg(view,num):
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 620" width="1040" height="620" role="img" aria-labelledby="title desc" font-family="Segoe UI, Arial, sans-serif"><title id="title">{e(view["title"])}</title><desc id="desc">{e(view["lead"])}</desc>',
       '<defs><linearGradient id="header"><stop stop-color="#09253e"/><stop offset="1" stop-color="#17466a"/></linearGradient>']
    for k,(_,ink,_) in STATUS.items():
        s.append(f'<marker id="a-{k}" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0 0l9 4.5L0 9z" fill="{ink}"/></marker>')
    s.append('</defs><rect width="1040" height="620" rx="18" fill="#f7fafc"/><path d="M18 0h1004q18 0 18 18v62H0V18Q0 0 18 0z" fill="url(#header)"/>')
    s.extend([txt(34,30,f"NOVEX ARCHITECTURE   /   {num:02d} OF 07",12,"#a9dff8",700),txt(34,61,view["title"],28,"#ffffff",700)])
    for row,lane in enumerate(view["lanes"]):
        y=95+row*165
        s.append(f'<rect x="22" y="{y}" width="996" height="134" rx="12" fill="#ebf2f8" stroke="#dbe6ef"/>')
        s.append(txt(40,y+23,lane,12,"#355873",700))
    for a,b,label,status in view["links"]:
        ax,ay=coord(a); bx,by=coord(b)
        if ay==by:
            ax,bx=(ax+CW,bx-5) if ax<bx else (ax,bx+CW+5)
            ay+=CH/2; by+=CH/2
        else:
            assert ax==bx and by>ay
            ax+=250; bx+=250; ay+=CH; by-=5
        _,ink,tint=STATUS[status]
        dash='' if status=="verified" else ' stroke-dasharray="6 5"'
        s.append(f'<path d="M{ax} {ay}L{bx} {by}" stroke="{ink}" stroke-width="2" fill="none"{dash} marker-end="url(#a-{status})"/>')
        if label:
            x,y=(ax+bx)/2,(ay+by)/2
            width=len(label)*5.8+14
            s.extend([f'<rect x="{x-width/2}" y="{y-10}" width="{width}" height="19" rx="7" fill="{tint}"/>',txt(x,y+3,label,10,ink,700,"middle")])
    for i,(title,detail,status,kind) in enumerate(view["cards"],1):
        x,y=coord(i)
        _,ink,_=STATUS[status]
        glyph_ink,glyph_tint=ICON_COLORS[kind]
        short={"future":"deferred"}.get(status,status).upper()
        s.extend([f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="11" fill="#fff" stroke="#b9ccdb"/>',
                  f'<rect x="{x+12}" y="{y+15}" width="35" height="35" rx="8" fill="{glyph_tint}"/>',
                  f'<path d="{ICONS[kind]}" transform="translate({x+18} {y+21})" fill="none" stroke="{glyph_ink}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
                  txt(x+56,y+29,title,15,"#102c41",700),txt(x+56,y+49,detail,11,"#456176"),
                  f'<circle cx="{x+60}" cy="{y+68}" r="3.5" fill="{ink}"/>',txt(x+69,y+72,short,10,ink,700)])
    s.extend([txt(34,594,view["note"],12,"#355873",600),'</svg>'])
    return "".join(s)

def render_drawio(view):
    root=ET.Element("mxfile",host="app.diagrams.net")
    diagram=ET.SubElement(root,"diagram",id=view["slug"],name=view["title"])
    model=ET.SubElement(diagram,"mxGraphModel",grid="1",page="1",pageWidth="1040",pageHeight="620")
    cells=ET.SubElement(model,"root")
    ET.SubElement(cells,"mxCell",id="0")
    ET.SubElement(cells,"mxCell",id="1",parent="0")
    def node(identifier,value,style,x,y,w,h):
        cell=ET.SubElement(cells,"mxCell",id=identifier,value=value,style=style,vertex="1",parent="1")
        ET.SubElement(cell,"mxGeometry",{"as":"geometry","x":str(x),"y":str(y),"width":str(w),"height":str(h)})
    node("h",e(view["title"]),"rounded=1;html=1;fillColor=#09253e;strokeColor=none;fontColor=#ffffff;fontSize=25;fontStyle=1;align=left;spacingLeft=20;",22,12,996,68)
    for row,lane in enumerate(view["lanes"]):
        node(f"lane{row}",lane,"rounded=1;html=1;fillColor=#ebf2f8;strokeColor=#dbe6ef;fontColor=#355873;fontStyle=1;align=left;verticalAlign=top;spacingLeft=16;spacingTop=6;",22,95+row*165,996,134)
    for i,(title,detail,status,_) in enumerate(view["cards"],1):
        label,ink,tint=STATUS[status]
        node(f"n{i}",f"<b>{e(title)}</b><br>{e(detail)}<br><font color='{ink}'>{e(label)}</font>",
             f"rounded=1;whiteSpace=wrap;html=1;fillColor={tint};strokeColor={ink};fontColor=#16344b;fontSize=13;",*coord(i),CW,CH)
    for i,(a,b,label,status) in enumerate(view["links"],1):
        _,ink,tint=STATUS[status]
        ax,ay=coord(a); bx,by=coord(b)
        points="exitX=0.8865;exitY=1;entryX=0.8865;entryY=0;"
        if ay==by:
            points="exitX=1;exitY=0.5;entryX=0;entryY=0.5;" if ax<bx else "exitX=0;exitY=0.5;entryX=1;entryY=0.5;"
        style=f"html=1;endArrow=block;strokeWidth=2;strokeColor={ink};labelBackgroundColor={tint};dashed={int(status!='verified')};{points}"
        edge=ET.SubElement(cells,"mxCell",id=f"e{i}",value=label,style=style,edge="1",parent="1",source=f"n{a}",target=f"n{b}")
        ET.SubElement(edge,"mxGeometry",{"as":"geometry","relative":"1"})
    node("foot",e(view["note"]),"text;html=1;align=left;fontColor=#355873;whiteSpace=wrap;",34,579,972,33)
    ET.indent(root)
    return ET.tostring(root,encoding="unicode")

def url(i,prefix):
    return prefix+("index.html" if i==0 else f'pages/{VIEWS[i]["slug"]}.html')

def render_page(view,index):
    pre="" if index==0 else "../"
    title,slug=view["title"],view["slug"]
    def current(i):
        return 'aria-current="page"' if i==index else ""
    nav="".join(f'<a href="{url(i,pre)}" {current(i)}>{icon(item["icon"],18)}<span>{e(item["short"])}</span></a>' for i,item in enumerate(VIEWS))
    cards="".join(f'<a class="gallery-card" href="{url(i,pre)}" {current(i)}><span class="card-top"><span class="number">{i+1:02d}</span>{icon(item["icon"],29)}</span><strong>{e(item["short"])}</strong></a>' for i,item in enumerate(VIEWS))
    legend="".join(f'<li><i style="--dot:{ink}"></i>{e(label)}</li>' for label,ink,_ in STATUS.values())
    employees="".join(f'<li><span class="initials">{i:02d}</span><span><strong>{name}</strong><small>{e(dept)} · {e(case)}</small></span></li>' for i,(name,dept,case) in enumerate(EMPLOYEES,1))
    phases=[("Joiner","Pre-board, provision and equip"),("Mover","Transfer and review access"),("Leaver","Revoke access and recover assets")]
    stages="".join(f'<li><i></i><span><b>{phase}</b><small>{task}</small></span></li>' for phase,task in phases)
    d=f"{pre}diagrams/{slug}"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Novex Enterprise</title><link rel="stylesheet" href="{pre}assets/gallery.css"></head><body>
<a class="skip" href="#diagram">Skip to architecture diagram</a>
<header class="masthead"><div class="brand"><img src="{pre}assets/novex-mark.svg" alt=""><div><strong>NOVEX</strong><span>ENTERPRISE</span></div></div><div class="mast-title"><h1>Enterprise IAM Architecture Gallery</h1><p>Identity governance · Access management · Endpoint security · Service operations</p></div><div class="edition"><b>ENTERPRISE IAM LAB</b><span>Identity &amp; Access Management Portfolio</span></div></header>
<main class="shell"><div class="workspace"><aside class="sidebar"><section class="side-panel"><h2>Architecture</h2><nav aria-label="Architecture views">{nav}</nav></section><section class="side-panel legend"><h2>Implementation status</h2><ul>{legend}</ul><p>Blue is reserved for completed guided training.</p></section></aside>
<section class="center" id="diagram" tabindex="-1"><div class="section-tag"><span>{e(view["kicker"])}</span><span>DEC 11, 2026</span></div><p class="lead">{e(view["lead"])}</p><figure class="diagram"><img src="{d}.svg" alt="{e(title)}. Relationship details follow below." width="1040" height="620"></figure>
<div class="export" aria-label="Diagram downloads"><a href="{d}.svg">SVG</a><a href="{d}.png">PNG</a><a href="{d}.drawio" download>Editable Draw.io</a><a href="{pre}pages/{slug}.md">Documentation</a></div>
<div class="state"><section><h3>Current state</h3><p>{e(view["current"])}</p></section><section><h3>Target state</h3><p>{e(view["target"])}</p></section></div></section>
<aside class="right"><section class="side-panel"><h2>Featured lifecycle scenario</h2><div class="person"><img src="{pre}assets/lifecycle-avatar.svg" alt=""><div><strong>Finance Analyst</strong><span>Joiner · Mover · Leaver</span><small>Proposed training case</small></div></div><ul class="stages">{stages}</ul></section><section class="side-panel"><h2>Fictional service desk scenarios</h2><ul class="employees">{employees}</ul></section></aside></div>
<section class="gallery-strip"><div class="strip-heading"><h2>Explore the architecture gallery</h2><a href="{pre}Novex-Architecture-Reference.pdf">Combined PDF</a></div><nav class="card-grid" aria-label="Architecture gallery cards">{cards}</nav></section>
<footer><span>Novex Enterprise · Local portfolio preview</span><span>Infrastructure prepared with AI assistance. Learner competencies are assessed separately.</span></footer></main></body></html>"""

def render_markdown(view):
    slug=view["slug"]
    nav=" · ".join(f'[{i+1:02d} {v["short"]}]({v["slug"]}.md)' for i,v in enumerate(VIEWS))
    rows="\n".join(f'| {title} | {detail} | {STATUS[status][0]} |' for title,detail,status,_ in view["cards"])
    links="\n".join(f'- **{view["cards"][a-1][0]} → {view["cards"][b-1][0]}** — {label or "Diagram sequence"} · {STATUS[status][0]}' for a,b,label,status in view["links"])
    if slug=="service-desk":
        links+="\n\n## Fictional operational scenarios\n\n| Training role | Business function | Scenario |\n| --- | --- | --- |\n"
        links+="\n".join(f"| {name} | {dept} | {case} |" for i,(name,dept,case) in enumerate(EMPLOYEES,1))
    return f"""# {view['title']}

{nav}

{view['lead']}

![{view['title']}](../diagrams/{slug}.svg)

## Current state

{view['current']}

## Target state

{view['target']}

{view['note']}

## Systems and status

| System or capability | Scope | Status |
| --- | --- | --- |
{rows}

## Directional relationships

{links}

[Editable Draw.io](../diagrams/{slug}.drawio) · [High-resolution PNG](../diagrams/{slug}.png) · [Evidence and status](../Evidence.md)
"""

if __name__=="__main__":
    for i,view in enumerate(VIEWS):
        slug=view["slug"]
        write(f"diagrams/{slug}.svg",render_svg(view,i+1))
        write(f"diagrams/{slug}.drawio",render_drawio(view))
        write(f"pages/{slug}.md",render_markdown(view))
        write(url(i,""),render_page(view,i))
    sections="".join(f'<section><img src="diagrams/{v["slug"]}.svg" alt="{e(v["title"])}"><article><div><h2>Current state</h2><p>{e(v["current"])}</p></div><div><h2>Target state</h2><p>{e(v["target"])}</p></div></article><footer>Novex Enterprise · Architecture reference · {i+1:02d} / 07</footer></section>' for i,v in enumerate(VIEWS))
    write("reference-print.html","""<!doctype html><meta charset="utf-8"><title>Novex Architecture Reference</title><style>@page{size:297mm 210mm;margin:9mm 13mm}*{box-sizing:border-box}body{margin:0;color:#14354e;font:11pt Segoe UI,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}section{break-after:page}section:last-child{break-after:auto}img{display:block;margin:auto;width:251mm;height:150mm}article{display:grid;grid-template-columns:1fr 1fr;gap:8mm;padding:2mm 4mm}h2{font-size:11pt;margin:0}p{font-size:9pt;line-height:1.3;margin:1mm 0 0}footer{font-size:8pt;margin:3mm 4mm 0;color:#42607a}</style>"""+sections)
