"""Give the six licensed CCI texts individual readers, with separate editorial guides."""
import json
import re
from itertools import groupby

from edition_v8 import E, bounds, glyph, linked, standard
from edition_v10 import header, improve_directory


CREEDS = ("apostles","nicene","athanasian")
FORMS = ("belgic","heidelberg","dort")
SYMBOLS = dict(zip(CREEDS+FORMS,("book","fire","shield","scale","spark","map")))


def structure_map(key, guide, count):
    units=guide["groups"]
    visual=[]
    links=[]
    stem=key+("-p" if key in CREEDS else "-")
    for index, item in enumerate(units):
        start,label=item[:2]
        stop=units[index+1][0]-1 if index+1<len(units) else count
        span=stop-start+1
        band=str(start) if start==stop else f"{start}–{stop}"
        anchor=f"#{stem}{start}"
        visual.append(f'<a href="{anchor}" data-band="{index%6}" style="--r11-weight:{span}" '
                      f'aria-label="{E(label)}，{E(band)}">{span}</a>')
        links.append(f'<a href="{anchor}" data-band="{index%6}"><b>{E(label)}</b><span>{E(band)}</span></a>')
    unit = "自然段" if key in CREEDS else {"belgic":"条","heidelberg":"问","dort":"文本单元"}[key]
    return ('<nav class="r11-structure" id="read-structure" aria-label="全文结构图">'
            f'<p>{glyph("scale")} <b>结构图</b> <small>按{unit}数显示比例，点选可跳到正文。</small></p>'
            f'<div class="r11-meter">{"".join(visual)}</div><div class="r11-legend">{"".join(links)}</div></nav>')


def nearby(links, label):
    return (f'<nav class="r11-actions" aria-label="{E(label)}">'
            +''.join(f'<a href="{E(path)}">{E(title)}</a>' for path,title in links)
            +f'<button type="button" data-r11-print hidden>{glyph("book")} 打印原文</button></nav>')


def clean_creed(html, key, guide):
    nav=bounds(html,"nav",r'class="clean-nav"')
    if nav:
        html=html[:nav[0]]+html[nav[1]:]
    start,stop=bounds(html,"main",r'class="clean-reader"')
    main=html[start:stop]
    a,b=bounds(main,"div",r'class="original-body"')
    number=0
    def mark(match):
        nonlocal number
        number+=1
        return f'<p id="{key}-p{number}"{match[1]}>'
    original=re.sub(r'<p([^>]*)>',mark,main[a:b])
    rail=structure_map(key,guide,number)
    tools=nearby((("library.html#readers","六份原文"),(f"{key}-study.html","逐条深读"),("memorize.html","背诵")),"阅读操作")
    orientation=(f'<details class="r11-guide"><summary>{glyph("spark")} 原文导读</summary><p>{E(guide["focus"])}</p></details>')
    main=main[:a]+tools+rail+orientation+original+main[b:]
    return html[:start]+main+html[stop:]


def read_units(key, rows, start, render):
    content=[]
    if key=="heidelberg":
        # Preserve the question already included in the CCI body. Add only the Lord's Day label.
        for day,batch in groupby(enumerate(rows,start),lambda p:p[1]["lord_day"]):
            content.append(f'<h3 class="r11-day">{glyph("book")} 第 {day} 主日</h3>')
            for number,row in batch:
                content.append(text_unit(key,number,row,render))
    else:
        content.extend(text_unit(key,i,row,render) for i,row in enumerate(rows,start))
    return ''.join(content)


def text_unit(key, number, row, render):
    title=E(row["title"])
    heading='' if key=="heidelberg" else f'<h3>{title}</h3>'
    class_name = 'r11-unit r11-rejections' if row["title"]=="错谬反驳" else "r11-unit"
    return (f'<article class="{class_name}" id="{key}-{number}" aria-label="{title}" data-original-unit>'
            f'{heading}<div class="original-body">{render(row)}</div>'
            f'<p class="r11-attribution"><a href="{E(row["source"])}" target="_blank" rel="noopener">CCI 对应原文 ↗</a></p></article>')


def form_reader(old, key, doc, guide, render):
    rows=doc["sections"]
    data=guide["groups"]
    blocks=[]
    local=[("read-structure","结构图"),("read-original","完整原文")]
    children={}
    toc_details=[]
    for i,(start,title,summary) in enumerate(data):
        stop=data[i+1][0]-1 if i+1<len(data) else len(rows)
        group_id=f"read-part-{i+1}"
        local.append((group_id,title))
        items=tuple((f"{key}-{n}",rows[n-1]["title"]) for n in range(start,stop+1))
        children[group_id]=items
        anchor_list=''.join(f'<li><a href="#{anchor}">{E(label)}</a></li>' for anchor,label in items)
        toc_details.append(f'<details><summary>{E(title)}</summary><ul>{anchor_list}</ul></details>')
        blocks.append(f'<section class="r11-part" id="{group_id}"><h2>{E(title)}</h2>'
                      f'<details class="r11-guide"><summary>{glyph("spark")} 本段导读</summary><p>{E(summary)}</p></details>'
                      +read_units(key,rows[start-1:stop],start,render)+'</section>')
    sidebar=(f'<aside class="r11-inline-toc" aria-label="全文定位"><details><summary>{glyph("menu")} 全篇条目</summary>'
             f'{"".join(toc_details)}</details></aside>')
    controls=nearby((("library.html#readers","六份原文"),("library.html#read-together","主题对读")),"阅读操作")
    face=(f'<header class="r11-title"><div><p>{E(guide["history"])}</p><h1>{E(doc["title"])}</h1>'
          f'<p>{E(guide["hint"])}</p></div></header>')
    intro=(f'<details class="r11-guide r11-whole-guide"><summary>{glyph("spark")} 全篇导读</summary>'
           f'<p>{E(guide["focus"])}</p></details>')
    scope=(' <p>指定 CCI 版依四项分组刊载，含 59 条正面条文及 4 组驳谬；其他版本的独立结语在指定版本中未收录。</p>'
           if key=="dort" else "")
    source=(f'<details class="r11-guide r11-source" id="read-source"><summary>版本与出处</summary>'
            '<p>全文采用经授权使用的 CCI《敬拜手册》2015 年中文版本。正文、注号和经文出处同源。结构图与导读属于本站编排。</p>'
            +scope+f'<p><a href="{E(doc["source"])}">CCI 文件目录</a> · <a href="text-verification.json">正文校验清单</a></p></details>')
    assembly=(face+controls+structure_map(key,guide,len(rows))+intro+sidebar
              +f'<div id="read-original" class="r11-original-flow">{"".join(blocks)}</div>'+source)
    local.append(("read-source","版本与出处"))
    page=f"reader-{key}.html"
    html=standard(old,page,doc["title"]+" · 原文",linked(assembly),tuple(local),subsections=children)
    pos=bounds(html,"header",r'class="r8-header"')
    html=html[:pos[0]]+header(page,html)+html[pos[1]:]
    html=improve_directory(page,html)
    return html.replace('<body class="r8 ', '<body class="r10 r11-form r8 ',1).replace(
        '</head>','<link rel="stylesheet" href="connections-v9.css?v=9"><script src="connections-v9.js?v=9" defer></script>'
        '<link rel="stylesheet" href="reading-room-v10.css?v=10"><script src="reading-room-v10.js?v=10" defer></script></head>',1)


def reader_hub(docs,data):
    formats={"apostles":"传统十二条","nicene":"会议传统","athanasian":"42 段","belgic":"37 条","heidelberg":"52 主日 · 129 问","dort":"四部分 · 63 个文本单元"}
    cards=[]
    for key in CREEDS+FORMS:
        cards.append(f'<a href="reader-{key}.html"><span>{glyph(SYMBOLS[key])}</span><div><b>{E(docs[key]["title"])}</b>'
                     f'<small>{E(formats[key])} · {E(data[key]["hint"])}</small></div>{glyph("arrow")}</a>')
    summary=('<section class="r11-hub" id="readers"><h2>六份原文 · 独立阅读</h2>'
             '<p>各篇全文和原有脚注都在站内。点主题结构图可跳至对应段落。</p>'
             f'<div class="r11-shelf">{"".join(cards)}</div></section>')
    paths=[]
    for tone,(name,thesis,verse,steps) in enumerate(data["paths"]):
        chain=''.join(f'<li><a href="{E(url)}">{E(text)}</a></li>' for url,text in steps)
        paths.append(f'<article class="r11-path" data-band="{tone}"><h3>{glyph("map")} {E(name)}</h3>'
                     f'<p>{E(thesis)}</p><p class="r11-path-verse">（{E(verse)}）</p><ol>{chain}</ol></article>')
    return summary+linked('<section class="r11-hub" id="read-together"><h2>从信经到联合信条</h2><div class="r11-paths">'
                          +''.join(paths)+'</div></section>')


def enrich_v11(root, docs, render):
    out=root/"dist"
    data=json.loads((root/"content/original-reading-v11.json").read_text(encoding="utf-8"))
    old=(out/"compare.html").read_text(encoding="utf-8")
    for key in FORMS:
        (out/f"reader-{key}.html").write_text(form_reader(old,key,docs[key],data[key],render),encoding="utf-8")
    for path in out.glob("*.html"):
        page=path.name
        html=path.read_text(encoding="utf-8")
        key=page.removeprefix("reader-").removesuffix(".html")
        if page=="library.html":
            place=bounds(html,"div",r'class="hero"')
            html=html[:place[0]]+'<header class="r11-title"><div><h1>认信原典</h1><p>三大信经与三项联合信条</p></div></header>'+reader_hub(docs,data)+html[place[1]:]
            html=html.replace("library-page","library-page toc-hidden",1)
        elif page.startswith("reader-") and key in CREEDS:
            html=clean_creed(html,key,data[key])
        if page=="index.html":
            html=html.replace('<section class="r10-entry" id="workshop">','<div class="r11-home-link"><a href="library.html#readers">'
                              +glyph("book")+' 六份原文与结构图 '+glyph("arrow")+'</a></div><section class="r10-entry" id="workshop">',1)
        if page in {"index.html","library.html"} or page.startswith("reader-"):
            html=html.replace('</head>','<link rel="stylesheet" href="original-reading-v11.css?v=11">'
                              '<script src="original-reading-v11.js?v=11" defer></script></head>',1)
        html=html.replace("GTstudy v10.0","GTstudy v11.0").replace("GTstudy v8.0","GTstudy v11.0")
        html=re.sub(r'reading-v8\.js\?v=\d+','reading-v8.js?v=11',html)
        path.write_text(html,encoding="utf-8")
    index_file=out/"search-v8.json"
    index=json.loads(index_file.read_text(encoding="utf-8"))
    for key in FORMS:
        doc=docs[key]
        index.append({"title":doc["title"]+"原文","category":"独立清读","url":f"reader-{key}.html"})
        index.extend({"title":row["title"],"category":doc["title"],"url":f"reader-{key}.html#{key}-{i}"}
                     for i,row in enumerate(doc["sections"],1))
    index_file.write_text(json.dumps(index,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
