"""Build the creed-first reading room and its historical and doctrinal workshops."""
import json
import re

from edition_v8 import CREEDS, E, bounds, glyph, intro_block, linked, node, side, standard
from edition_v9 import topic_icon


HOME = {
    "apostles": ("信仰的骨架", "父创造，子救赎，圣灵使人得享救恩。", "洗礼认信 · 拉丁西方", ("创造","救赎","成圣"), "book"),
    "nicene": ("救主的身份", "为我们降世的圣子，与父同质。", "325／381／451 · 希腊语东方", ("真神","受生","同质"), "fire"),
    "athanasian": ("教义的边界", "一体三位，一位二性。两组问题要分开。", "晚期古代 · 拉丁西方", ("一体三位","一位二性","复活审判"), "shield"),
}
PALETTES = {"墨蓝纸页":"羊皮暖墨","雾海":"海图青","紫灰":"暮紫石","暖砂":"陶土金"}
PAGE_TOC = {
    "atlas.html": (("routes","历史路线"),("atlas-geography","地图"),("atlas-story","故事线"),("evidence","年代和史料"),
                   ("atlas-cases","历史读图"),("visual-lesson","短片"),("culture","区域文化"),("language-bridge","拉丁语与希腊语")),
    "background.html": (("start","整本圣经"),("panorama","应许与成全"),("covenant","圣约神学"),("union","三项联合信条"),("application","应用")),
    "library.html": tuple((key,title) for key,title in (("apostles","使徒信经"),("nicene","尼西亚信经"),("athanasian","亚他那修信经"),
                                                        ("belgic","比利时信条"),("heidelberg","海德堡要理问答"),("dort","多特信经"))),
}


def studio_icon(key):
    paths = {
        "down":"M12 3v17m-6-6 6 6 6-6M4 4h4m8 0h4",
        "scales":"M12 3v17M6 21h12M4 7h16M7 7l-4 7h8zm10 0-4 7h8z",
    }
    if key in paths:
        return ('<svg class="r8-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                'stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
                f'<path d="{paths[key]}"/></svg>')
    return topic_icon(key)


def emblems(key):
    lines = {
        "apostles": '<path d="M41 58h30v-9c-8-12-23-12-30 0v9zm30 0h30v-9c-8-12-23-12-30 0v9M71 46v19M34 66h74M51 54h11m17 0h11"/>',
        "nicene": '<circle cx="72" cy="45" r="26"/><path d="M72 10v10m0 50v10M38 45H27m90 0h-11M46 20l7 7m38 36 7 7m0-50-7 7M53 63l-7 7M61 40h22m-22 10h22"/>',
        "athanasian": '<path d="M72 14 45 26v18c0 15 12 27 27 34 15-7 27-19 27-34V26zM72 28v28M60 40h24M60 62h24"/>',
    }
    return ('<svg class="r10-emblem" viewBox="0 0 144 90" fill="none" aria-hidden="true">'
            '<path d="M5 22h134M5 69h134M20 6v78m104-78v78" opacity=".25"/>'
            f'<g stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{lines[key]}</g></svg>')


def home_cards():
    cards = []
    for key,meta in CREEDS.items():
        niche,claim,position,parts,symbol=HOME[key]
        name=meta[0]
        heading=f'home-{key}'
        terms=''.join(f'<li>{E(term)}</li>' for term in parts)
        cards.append(f'<article class="r10-creed" data-creed-tone="{key}" aria-labelledby="{heading}">'
                     f'<div class="r10-creed-art">{emblems(key)}<span>{glyph(symbol)} {E(niche)}</span></div>'
                     f'<div class="r10-creed-copy"><h2 id="{heading}"><a href="{key}-study.html">{name}</a></h2>'
                     f'<p>{E(claim)}</p><small>{E(position)}</small><ol aria-label="记忆线索">{terms}</ol>'
                     f'<div class="r10-action-row"><a class="r10-read" href="{key}-study.html">进入深读 {glyph("arrow")}</a>'
                     f'<a href="reader-{key}.html">清读原文</a></div></div></article>')
    return ''.join(cards)


def home_page(old):
    start,stop=bounds(old,"main",r'class="r8-main"')
    panorama=node(old,"section","panorama")
    themes=node(old,"section","themes")
    tools=node(old,"section","tools")
    footer_span=bounds(old,"footer",r'class="r8-footer"')
    footer=old[footer_span[0]:footer_span[1]]
    intro=('<header class="r10-home-title" id="top"><h1>三大信经</h1>'
           '<p>先读救恩的骨架，再认清救主是谁，最后辨明三一与基督的两性。</p></header>')
    workshop=('<section class="r10-entry" id="workshop"><div><h2>六道辨析题</h2>'
              '<p>给一句容易说错的话，回查经文、历史和信条，再试着亲口说明。</p></div>'
              f'<a class="r10-read" href="discernment.html">{glyph("scale")} 打开辨析工坊 {glyph("arrow")}</a></section>')
    material=(f'<main id="main" class="r8-main">{intro}<section class="r10-cards" id="plan" aria-label="三份信经概览">'
              +home_cards()+'</section>'+workshop+panorama+themes+tools+footer+'</main>')
    return old[:start]+material+old[stop:]


def dossier(key, data):
    title,summary=data["title"],data["summary"]
    panel = []
    index = []
    for i,(when,topic,place,description,anchor) in enumerate(data["stops"],start=1):
        location=f'{key}-station-{i}'
        index.append(f'<a href="#{location}"><time>{E(when)}</time><span>{E(topic)}</span></a>')
        panel.append(f'<article class="r10-stop" id="{location}"><small>{E(when)}</small><h4>{E(topic)}</h4>'
                     f'<strong>{glyph("map")} {E(place)}</strong><p>{E(description)}</p>'
                     f'<a href="atlas.html#{E(anchor)}">进图册定位 {glyph("arrow")}</a></article>')
    distinctions=[]
    for label,head,text,anchor,verse,confession,cite in data["distinctions"]:
        distinctions.append(f'<article><h4>{E(label)}</h4><strong>{E(head)}</strong><p>{E(text)}</p>'
                            f'<p class="r10-evidence-link">（{E(verse)}）</p><a href="#{E(anchor)}">回信经条目</a> · '
                            f'<a href="library.html#{E(confession)}">{E(cite)}</a></article>')
    source,url=data["source"]
    concept = ''
    if key=="athanasian":
        concept = ('<div id="two-questions" class="r10-theology-map" aria-label="三一与道成肉身的两组问题">'
                   '<section><h3>论三一神</h3><p class="r10-node">同有一个神性</p><ol><li>父</li><li>子</li><li>圣灵</li></ol>'
                   '<p>父、子、灵是三个有真实区别的位格。每一位都是完全的神。</p></section>'
                   '<section><h3>论耶稣基督</h3><p class="r10-node">同一位圣子</p><ol><li>完全的神性</li><li>完全的人性</li></ol>'
                   '<p>联合的是两性。取了人性并为我们受苦的是圣子这同一位格。</p></section></div>')
    return linked(
        f'<section class="r10-dossier" id="context-dossier" data-creed-tone="{key}"><h2>{E(title)}</h2>'
        f'<p class="r10-keyline">{E(summary)}</p><div id="history-track"><h3>{glyph("map")} 历史坐标</h3>'
        f'<nav class="r10-rail" aria-label="历史节点">{"".join(index)}</nav><div class="r10-stop-grid">{"".join(panel)}</div></div>'
        f'<div id="doctrine-keys"><h3>{glyph("scale")} 这份信经要分清的三件事</h3>'
        f'<div class="r10-keys">{"".join(distinctions)}</div></div>'+concept+
        f'<small class="r10-doc-source"><a href="{E(url)}">{E(source)} ↗</a></small></section>')


def workshop(old, cases):
    tiles=''.join(f'<a href="#case-{E(c["id"])}" data-creed-tone="{E(c["tone"])}">{studio_icon(c["icon"])}{E(c["label"])}</a>' for c in cases)
    content=[]
    for case in cases:
        ident='case-'+case["id"]
        clues=''.join(f'<li><h4>{E(label)}</h4><b>{E(title)}</b><p>{E(text)}</p></li>'
                      for label,title,text in case["moves"])
        references=''.join(f'<a href="{E(href)}">{E(title)}</a>' for href,title in case["readings"])
        content.append(f'<article class="r10-case" id="{E(ident)}" data-creed-tone="{E(case["tone"])}">'
                       f'<h2>{studio_icon(case["icon"])} {E(case["label"])}</h2>'
                       f'<p class="r10-claim"><b>待辨句</b> {E(case["claim"])}</p>'
                       f'<details class="r10-answer" id="{E(ident)}-analysis"><summary>{glyph("scale")} 辨析与证据</summary>'
                       f'<p class="r10-keyline">{E(case["verdict"])}</p><ol class="r10-argument">{clues}</ol>'
                       f'<div class="r10-links">{references}</div></details>'
                       f'<details class="r10-answer" id="{E(ident)}-recall"><summary>{glyph("spark")} {E(case["question"])}</summary><p>{E(case["answer"])}</p></details></article>')
    local=(("case-map","六道问题"),)+tuple(("case-"+case["id"],case["label"]) for case in cases)
    subdivisions={"case-"+case["id"]:(("case-"+case["id"]+"-analysis","辨析与证据"),("case-"+case["id"]+"-recall","闭卷复述")) for case in cases}
    title=intro_block("辨析工坊","","三份信经 · 六道问题","scale","先用一句话回答，再展开查经文和教义依据。")
    return standard(old,"discernment.html","辨析工坊",title+
                    f'<nav id="case-map" class="r10-tilebar" aria-label="选择辨析题">{tiles}</nav>'+
                    linked(''.join(content)),local,subsections=subdivisions)


def header(page, old):
    settings = 'data-r8-settings' in old
    is_library = page == 'library.html'
    controls = ''.join(f'<a href="{href}" aria-label="{label}"{" aria-current=page" if page==href else ""}>'
                       f'{glyph(icon)}<span>{label}</span></a>' for href,label,icon in (
                           ("index.html","三经","home"),("compare.html","对读","scale"),("memorize.html","背诵","book"),("library.html","原典","book")))
    options = (f'<button type="button" data-r8-settings aria-label="阅读设置" title="阅读设置" aria-haspopup="dialog">'
               f'{glyph("settings")}</button>') if settings else ''
    if is_library:
        options += '<button type="button" id="lib-toc-toggle" aria-controls="lib-toc" aria-expanded="false">章目</button>'
        options += '<button type="button" id="lib-print">打印</button>'
    return ('<header class="r8-header r10-header"><button type="button" class="r10-open" data-r8-toc '
            f'aria-label="全站目录" title="全站目录" aria-controls="r8-directory" aria-expanded="false">{glyph("menu")}</button>'
            f'<nav class="r10-toplinks" aria-label="主要导航">{controls}</nav><div class="r8-actions">{options}</div></header>')


def improve_directory(page, html):
    if 'id="r8-directory"' not in html:
        html=html.replace('</header>', '</header>'+side(page,PAGE_TOC.get(page,())),1)
    start,stop=bounds(html,"aside",r'\bid="r8-directory"')
    menu=html[start:stop]
    menu=menu.replace('id="r8-directory"','id="r8-directory" hidden',1)
    menu=menu.replace('</button></div>', '</button></div><div class="r10-current" data-r10-current hidden></div>',1)
    menu=menu.replace('查找条目…','找信经、关键词或小节').replace('搜索信经条目','搜索全站目录')
    menu=menu.replace('<summary>专题与原典</summary>', '<summary>专题与原典</summary><a href="discernment.html">辨析工坊</a>'
                      '<a href="sources.html">来源与版本</a><a href="index.html#plan">三经概览</a>')
    readers=PAGE_TOC["library.html"]
    clean='<details><summary>六份清读原文</summary>'+''.join(f'<a href="reader-{key}.html">{name}</a>' for key,name in readers)+'</details>'
    menu=menu.replace('</nav>',clean+'</nav>',1)
    if page == "index.html":
        menu=menu.replace('<a href="#tools">', '<a href="#workshop">六道辨析题</a><a href="#tools">')
    if page.endswith("-study.html"):
        menu=menu.replace('<a href="#clauses">', '<a href="#context-dossier">本篇导读</a><a href="#history-track">历史坐标</a>'
                          '<a href="#doctrine-keys">教义辨析</a><a href="#clauses">')
    if page=="athanasian-study.html":
        menu=menu.replace('<a href="#clauses">','<a href="#two-questions">三一与道成肉身图</a><a href="#clauses">')
    return html[:start]+menu+html[stop:]


def enrich_v10(root):
    out=root/"dist"
    data=json.loads((root/"content/creed-workshop-v10.json").read_text(encoding="utf-8"))
    compare=(out/"compare.html").read_text(encoding="utf-8")
    (out/"discernment.html").write_text(workshop(compare,data["cases"]),encoding="utf-8")
    for path in out.glob("*.html"):
        page=path.name
        html=path.read_text(encoding="utf-8")
        if page=="index.html":
            html=home_page(html)
        elif page.endswith("-study.html"):
            key=page.removesuffix("-study.html")
            html=html.replace(f'<section class="r8-section" id="{key}">',dossier(key,data["dossiers"][key])+f'<section class="r8-section" id="{key}">',1)
            html=html.replace('<h2>先读懂这份信经</h2>', '<h2>读经与认信互证</h2>',1)
        elif page=="compare.html":
            html=html.replace('<section class="r8-section" id="compare-hard">','<div class="r10-entry"><h2>从对照到准确表达</h2>'
                              '<a class="r10-read" href="discernment.html">用六道题辨析三经 ↗</a></div><section class="r8-section" id="compare-hard">',1)
        hd=bounds(html,"header",r'class="r8-header"')
        if hd:
            html=html[:hd[0]]+header(page,html)+html[hd[1]:]
            html=improve_directory(page,html)
        html=re.sub(r'<body class="', '<body class="r10 ',html,count=1)
        for before,after in PALETTES.items():
            html=html.replace(f'>{before}<',f'>{after}<')
        html=html.replace('GTstudy v9.0','GTstudy v10.0').replace('GTstudy v8.0','GTstudy v10.0')
        html=re.sub(r'reading-v8\.js\?v=\d+', 'reading-v8.js?v=10',html)
        if 'connections-v9.css' not in html:
            html=html.replace('</head>','<link rel="stylesheet" href="connections-v9.css?v=9"><script src="connections-v9.js?v=9" defer></script></head>',1)
        html=html.replace('</head>','<link rel="stylesheet" href="reading-room-v10.css?v=10"><script src="reading-room-v10.js?v=10" defer></script></head>',1)
        path.write_text(html,encoding="utf-8")
    search_file=out/"search-v8.json"
    index=json.loads(search_file.read_text(encoding="utf-8"))
    index.extend({"title":case["label"],"category":"辨析工坊","url":"discernment.html#case-"+case["id"]} for case in data["cases"])
    for key,d in data["dossiers"].items():
        index.extend({"title":stop[1]+" "+stop[2],"category":CREEDS[key][0],"url":f"{key}-study.html#{key}-station-{i}"}
                     for i,stop in enumerate(d["stops"],1))
    index.extend({"title":title,"category":"原典","url":f"library.html#{key}"} for key,title in PAGE_TOC["library.html"])
    index.extend({"title":name+"清读原文","category":"清读","url":f"reader-{key}.html"} for key,(name, *_) in CREEDS.items())
    search_file.write_text(json.dumps(index,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
