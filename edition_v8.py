"""Publish focused V8 reading pages from the verified GTstudy source and V7 components."""
import json
import re
from html import escape

from edition_v6 import Linker
from edition_v7 import icon as old_icon


CREEDS = {
    "apostles": ("使徒信经", "救恩怎样发生", "洗礼与入门认信", "罗马与阿奎莱亚 · 拉丁西方", "map"),
    "nicene": ("尼西亚信经", "救主必须是谁", "教会大会与共同敬拜", "325／381／451 · 希腊语东方", "fire"),
    "athanasian": ("亚他那修信经", "怎样准确地宣认", "教义辨析与教理教导", "晚期古代的拉丁西方 · 作者不详", "shield"),
}
SECTIONS = {
    "apostles": (("父与创造","a01"),("子的降卑与升高","a02"),("圣灵、教会与终末","a08")),
    "nicene": (("独一的神与圣子","n01"),("为我们成就的救赎","n05"),("圣灵、教会与复活","n10")),
    "athanasian": (("认信的关切","t01"),("一体三位","t02"),("一位二性","t07"),("复活与审判","t11")),
}
INTRO = {
    "apostles": ("信心所认的是一段真实的救恩历史。父创造，子取了人性、受死并复活，圣灵施行救恩，使基督的百姓盼望身体复活。",
                 "从亚当到末后的亚当，代表改变了人的结局。洗礼的三一之名把受洗者的公开认信系于基督的死与复活。罗5:12–19；罗6:3–5。",
                 "西方洗礼传统逐步形成简明的信仰纲要。约400年鲁非努记录阿奎莱亚的用语，并与罗马做对照。两地措辞的差别使我们能分辨共同认信与各地传授方式。",
                 "culture-aquileia", "海德堡要理问答第23–58问以此信经解释信心所信的内容。"),
    "nicene": ("基督施行的是上帝亲自成就的救恩。圣子永恒受生，与父同具神性。圣灵赐生命，并与父子同受敬拜。",
                "恩典之约的中保能将人带到父面前，因为他是真神，也取了完整人性。圣灵使人分享基督所成就的救恩。约1:1–3；弗1:3–14。",
                "先读325年尼西亚的短式文本，再看381年的会议背景。451年会议记录见证通行长式文本。CCI 中文原典所据的西方礼仪文本包括后来加入的「和子」。",
                "culture-nicaea", "比利时信条第8–11条辨明三个位格、圣子与圣灵的神性。"),
    "athanasian": ("先辨认所说的对象。说三一神，谈一神性、三个位格。说耶稣基督，谈一位救主、完全的神性和人性。",
                    "受苦、受死的是永恒之子本人。藉着神性的能力，他在人性中担当审判，为我们赢得生命。约1:14；来2:14–18。",
                    "成文者无定论，语言和传承指向晚期古代的拉丁西方。传统名称连于亚他那修所维护的信仰。南高卢可作为可能的地域背景来考察。",
                    "culture-gaul", "海德堡问15–18与比利时信条第18–19条把二性与中保职分连起来。"),
}
PILLARS = (
    ("创造", "神造有形与无形的万有，并把人安置在与他的关系中。", "创1:26–28"),
    ("应许", "亚当背约以后，神主动应许救赎，借族长、律法和先知展开盼望。", "创3:15；创12:1–3"),
    ("成全", "永恒的子成为真人，顺服、受死并复活。圣灵使人联于基督。", "罗5:12–19；弗1:3–14"),
    ("终局", "基督再来审判，死人复活，神与他的子民同住。", "林前15:20–23；启21:1–5"),
)
NAV = (
    ("index.html", "首页", "home"), ("connections.html", "经文主线", "spark"), ("compare.html", "三经对读", "scale"),
    ("atlas.html", "历史图册", "map"), ("memorize.html", "背诵", "book"),
)
CSS = ("styles.css","v2.css","study.css","v4.css","v5.css","v6.css","gt7.css","reading-v8.css")


def glyph(name):
    paths = {"menu":"M4 6h16M4 12h12M4 18h16", "scale":"M12 3v17M6 21h12M4 7h16m-14 1L3 14h6zm12 0-3 6h6z",
             "arrow":"M4 12h15m-6-6 6 6-6 6", "settings":"M5 4v16m7-16v16m7-16v16M3 9h4m3 6h4m3-7h4",
             "spark":"M12 2l2.6 7.4L22 12l-7.4 2.6L12 22l-2.6-7.4L2 12l7.4-2.6Z"}
    if name not in paths:
        return old_icon(name).replace('class="gt7-icon"', 'class="r8-icon"')
    return f'<svg class="r8-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[name]}"/></svg>'


def linked(markup):
    return "".join(Linker(markup).parts)


def bounds(source, tag, selector):
    start = re.search(rf"<{tag}\b(?=[^>]*{selector})[^>]*>", source)
    if start is None:
        return None
    depth = 0
    for match in re.finditer(rf"</?{tag}\b[^>]*>",source[start.start():]):
        depth += -1 if match[0].startswith("</") else 1
        if depth == 0:
            return start.start(), start.start()+match.end()
    raise ValueError(f"Unclosed {tag} matching {selector}")


def node(source, tag, key):
    pos = bounds(source, tag, rf'\bid="{re.escape(key)}"')
    return source[pos[0]:pos[1]] if pos else ""


def fragment(source, tag, key):
    outer = node(source, tag, key)
    return outer[outer.index(">")+1:outer.rindex("</")] if outer else ""


def trim_head(section):
    # Each old section starts with one title/intro block, now carried by the page header.
    span = bounds(section,"div",r'class="section-head"')
    return section[:span[0]]+section[span[1]:] if span else section


def chrome(page, directory=True, library=False):
    nav = "".join(f'<a href="{url}"{" aria-current=page" if page == url else ""}>{glyph(icon)}<span>{title}</span></a>' for url,title,icon in NAV)
    directory_button = (
        f'<button type="button" id="lib-toc-toggle" aria-controls="lib-toc" aria-expanded="false">{glyph("menu")}目录</button>'
        if library else f'<button type="button" data-r8-toc aria-controls="r8-directory" aria-expanded="false">{glyph("menu")}目录</button>'
    ) if directory else ""
    setup = (f'<button type="button" data-r8-settings aria-haspopup="dialog" aria-controls="r8-settings">{glyph("settings")}'
             f'<span class="r8-settings-label">设置</span></button>')
    return (f'<header class="r8-header"><a class="r8-brand" href="index.html"><i>{glyph("spark")}</i><span>三大信经<span class="r8-brand-sub">GTstudy</span></span></a>'
            f'<nav class="r8-primary" aria-label="主要导航">{nav}</nav><div class="r8-actions">{directory_button}{setup}'
            + ('<button type="button" id="lib-print">打印</button>' if library else '') + '</div></header>')


def side(page, local=(), subsections=None):
    primary = "".join(f'<a href="{key}-study.html"{" aria-current=page" if page==key+"-study.html" else ""}>{glyph(meta[4])}{meta[0]}</a>'
                      for key,meta in CREEDS.items())
    other = (("connections.html","经文与信经"),("compare.html","三经对读"),("atlas.html","历史地图"),("memorize.html","背诵工坊"),
             ("background.html","圣经与圣约"),("library.html","六份原典"))
    aux = "".join(f'<a href="{url}"{" aria-current=page" if page==url else ""}>{name}</a>' for url,name in other)
    local_html = []
    for ident,name in local:
        items = (subsections or {}).get(ident, ())
        if items:
            nested = ''.join(f'<a href="#{E(item_id)}">{E(title)}</a>' for item_id,title in items)
            local_html.append(f'<details data-r9-branch="{E(ident)}"><summary>{E(name)}</summary>'
                              f'<a href="#{E(ident)}">分组起点</a>{nested}</details>')
        else:
            local_html.append(f'<a href="#{E(ident)}">{E(name)}</a>')
    contents=f'<details open><summary>本页章节</summary>{"".join(local_html)}</details>' if local else ""
    return ('<aside class="r8-sidebar" id="r8-directory"><div class="r8-side-head"><b>目录</b>'
            '<button type="button" data-r8-close aria-label="关闭目录">×</button></div>'
            '<input class="r8-search" type="search" placeholder="查找条目…" aria-label="搜索信经条目" data-r8-search>'
            '<div class="r8-results" data-r8-results aria-live="polite" hidden></div>'
            '<div class="r9-toc-tools" role="group" aria-label="目录展开层级">'
            '<button type="button" data-r9-toc-level="main">一级</button>'
            '<button type="button" data-r9-toc-level="chapters">章节</button>'
            '<button type="button" data-r9-toc-level="all">全部</button></div>'
            f'<nav aria-label="阅读目录"><details open><summary>三篇深读</summary>{primary}</details>'
            +contents+f'<details><summary>专题与原典</summary>{aux}</details></nav></aside>')


def E(text):
    return escape(str(text),quote=True)


def reframe_settings(source):
    selection = bounds(source, "div", r'class="study-tools\b')
    if not selection:
        return source
    start,end=selection
    content = source[start:end]
    rest = source[:start]+source[end:]
    settings = ('<dialog id="r8-settings" class="r8-settings"><div class="r8-settings-head"><h2>阅读设置</h2>'
                '<button type="button" data-r8-settings-close aria-label="关闭阅读设置">×</button></div>'
                '<div class="r8-view-options"><label>字号 <input type="range" min="18" max="28" step="1" data-r8-font></label>'
                '<label><input type="checkbox" data-r8-motion>轻量动效</label></div>'+content+'</dialog>')
    return rest.replace("</body>",settings+"</body>",1)


def footer():
    return ('<footer class="r8-footer"><span>三大信经深读 · GTstudy v8.0</span><div>'
            '<a href="sources.html">来源与版本</a><a href="https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy">项目记录</a></div></footer>')


def head(title,front=False,extra=""):
    style="reading-v8.css" if front else "site-v8.css"
    theme='<script src="theme-init.js"></script>'
    return ('<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="theme-color" content="#f5f7fc"><title>{E(title)} | GTstudy</title>'
            f'<link rel="icon" href="favicon.svg">{theme}<link rel="stylesheet" href="{style}?v=8">{extra}</head>')


def overlays(old):
    return "".join(node(old,tag,key) for tag,key in (("div","selection-tools"),("dialog","mark-editor"),("dialog","notes-library"),
                    ("div","study-toast"),("aside","scripture-panel"))) + node(old,"script","scripture-story") + dock(old)


def dock(old):
    span=bounds(old,"nav",r'class="corner-nav"')
    return old[span[0]:span[1]] if span else ""


def scripts(names):
    return "".join(f'<script src="{name}.js?v=8" defer></script>' for name in names)


def standard(old,page,title,content,local=(),extra_scripts=(),data="",subsections=None):
    styles = bounds(old,"div",r'class="study-tools\b')
    preferences = old[styles[0]:styles[1]] if styles else ""
    body=(head(title)+f'<body class="r8 r8-reading" data-route="{page}"><a class="skip" href="#main">跳到正文</a>'
          +chrome(page)+f'<div class="r8-shell">{side(page,local,subsections)}<main id="main" class="r8-main">'
          +content+preferences+footer()+'</main></div>'+overlays(old)+data
          +scripts(("study","v4","v5","v6","gt7","reading-v8",*extra_scripts))+'</body></html>')
    return reframe_settings(body)


def home(old):
    cards = "".join(f'<a href="{key}-study.html" class="r8-lesson" data-tone="{i}"><span class="r8-lesson-icon">{glyph(x[4])}</span>'
                    f'<span class="r8-lesson-copy"><b>{x[0]}</b><strong>{x[1]}？</strong><small>{x[2]}</small></span>{glyph("arrow")}</a>'
                    for i,(key,x) in enumerate(CREEDS.items()))
    flow = "".join(f'<li><b>{title}</b><p>{text}</p><small>{verse}</small></li>' for title,text,verse in PILLARS)
    quick = "".join(f'<a href="{url}">{glyph(icon)}<strong>{title}</strong></a>' for url,title,icon in NAV[1:])
    chart = ('<div class="r8-hero-art" aria-hidden="true"><svg viewBox="0 0 420 240" fill="none">'
             '<defs><pattern id="r8-grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" stroke="#9eb8fc" opacity=".15"/></pattern>'
             '<linearGradient id="r8-glow"><stop stop-color="#c2d4ff"/><stop offset="1" stop-color="#759efb"/></linearGradient></defs>'
             '<rect width="420" height="240" fill="url(#r8-grid)"/>'
             '<path d="M10 178H154Q180 178 180 153V78Q180 56 203 56H410M10 116H111Q138 116 138 142V198H410M10 58H74Q100 58 100 86V118H410" stroke="#7998ef" opacity=".53" stroke-width="1.5"/>'
             '<path d="M112 164H313M104 110h208M146 56h159" stroke="url(#r8-glow)" opacity=".7" stroke-width="1.5"/>'
             '<g fill="#15264e" stroke="#adc5ff" stroke-width="1.5"><circle cx="145" cy="164" r="23"/><circle cx="212" cy="110" r="27"/><circle cx="301" cy="56" r="22"/></g>'
             '<g stroke="#e4edff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M134 156h9l2 3 2-3h9v14h-9l-2 2-2-2h-9zm11 3v13"/>'
             '<path d="M200 105h24m-24 10h24"/><path d="m301 45 8 3v7c0 6-8 10-8 10s-8-4-8-10v-7zm-4 11 2 2 5-5"/></g></svg></div>')
    main = ('<div class="r8-hero" id="top"><div class="r8-hero-copy"><p class="r8-kicker">欧陆改革宗 · 信经深读</p><h1>三大信经</h1>'
            '<p>沿着圣经的救恩历史，读懂教会为何认信父、子、圣灵，以及基督如何拯救我们。</p>'
            f'<div class="r9-hero-actions"><a class="r8-cta" href="#panorama">先读圣经全景 {glyph("arrow")}</a>'
            f'<a href="#themes">按经文主题读 {glyph("arrow")}</a></div></div>{chart}</div>'
            '<section class="r8-path" id="plan"><h2>三篇深读</h2><div class="r8-lessons">'+cards+'</div></section>'
            '<section class="r8-section" id="panorama"><header><h2>从创造到新创造</h2><p>三份信经沿同一条救恩主线。圣经神学追踪应许怎样展开，圣约神学说明谁代表我们，以及神怎样把救恩赐给他的子民。</p></header>'
            + linked('<ol class="r8-bible-flow">'+flow+'</ol>')
            +f'<div class="r8-bridge"><a class="r8-cta" href="apostles-study.html">继续读《使徒信经》{glyph("arrow")}</a>'
            '<a href="background.html#covenant">读圣约背景</a></div></section>'
            '<!-- GTstudy topic routes -->'
            '<section class="r8-section" id="tools"><h2>专题与原典</h2><div class="r8-quick">'+quick+f'<a href="library.html">{glyph("book")}<strong>六份原典</strong></a></div></section>')
    # The home has no note editor or map library, so its critical path uses only its own small script.
    settings=('<dialog id="r8-settings" class="r8-settings"><div class="r8-settings-head"><h2>阅读配色</h2>'
              '<button type="button" data-r8-settings-close aria-label="关闭阅读设置">×</button></div>'
              '<div class="r8-home-palettes" role="group" aria-label="日间主题">'
              +''.join(f'<button type="button" data-r8-home-palette="{key}"><i></i>{label}</button>'
                       for key,label in (("forest","墨蓝纸页"),("ocean","雾海"),("violet","紫灰"),("amber","暖砂")))
              +'</div><button type="button" class="r8-secondary" data-r8-appearance>切换夜读</button></dialog>')
    return (head("三大信经深读",front=True)+'<body class="r8 r8-home"><a class="skip" href="#main">跳到正文</a>'+chrome("index.html")
            +f'<div class="r8-shell">{side("index.html",(("plan","三篇深读"),("panorama","圣经全景"),("themes","六条经文主线"),("tools","专题与原典")))}<main id="main" class="r8-main">'
            +main+footer()+"</main></div>"+settings+node(old,"aside","scripture-panel")+dock(old)+scripts(("v6","reading-v8"))+"</body></html>")


def intro_block(title, question, period, icon, description, actions=""):
    return (f'<header class="r8-title" id="top"><span class="r8-page-icon">{glyph(icon)}</span><div>'
            f'<p class="r8-kicker">{E(period)}</p><h1>{E(title)}</h1>'
            + (f'<p class="r8-question">{E(question)}</p>' if question else "")
            + f'<p class="r8-lead">{E(description)}</p>{actions}</div></header>')


def creed(old,key):
    name,question,use,period,icon = CREEDS[key]
    explanation,covenant,history,place,confession=INTRO[key]
    page=f"{key}-study.html"
    section=node(old,"section",key)
    original=node(section,"div","original-"+key)
    articles=[]
    for item in re.finditer(r'<article class="clause [^"]+" id="([^"]+)">', section):
        ident=item[1]
        article=node(section,"article",ident)
        title=re.search(r'<h3>(.*?)</h3>',article,re.S)[1]
        num=re.search(r'<span class="tag">(.*?)</span>',article,re.S)[1]
        body=bounds(article,"div",r'class="clause-body"')
        articles.append((ident,title,num,article[body[0]:body[1]]))
    first=articles[0][0]
    groups=[]
    for title,start in SECTIONS[key]:
        groups.append((title,start,next(i for i,x in enumerate(articles) if x[0]==start)))
    modules=[]
    directory={}
    for i,(label,_,start) in enumerate(groups):
        stop=groups[i+1][2] if i+1<len(groups) else len(articles)
        rows="".join(f'<details class="r8-clause clause theme-{key}" id="{ident}"><summary><span class="r8-range">{num}</span>'
                     f'<h3>{title}</h3></summary>{body}</details>' for ident,title,num,body in articles[start:stop])
        modules.append(f'<section id="part-{i+1}" class="r8-passage-group"><h3>{label}</h3>{rows}</section>')
        directory[f"part-{i+1}"] = [(ident, re.sub(r"<[^>]*>","",title).split("：",1)[0]) for ident,title,_,_ in articles[start:stop]]
    guide_span=bounds(section,"figure",r'class="creed-illustration"')
    guide=section[guide_span[0]:section.index(original)]
    map_span=bounds(section,"section",r'class="gt7-memory"')
    memory_map=section[map_span[0]:map_span[1]] if map_span else ""
    study_links=('<div class="r8-title-links"><a class="r8-cta" href="#'+first+'">逐条深读 '+glyph("arrow")+'</a>'
                 f'<a class="r8-secondary" href="reader-{key}.html">独立清读版</a></div>')
    previous="".join(f'<a href="{other}-study.html">{glyph(meta[4])}{meta[0]}{glyph("arrow")}</a>'
                     for other,meta in CREEDS.items() if other!=key)
    matter=(intro_block(name,question+"？",period,icon,explanation,study_links)
            +f'<section class="r8-section" id="{key}"><h2>先读懂这份信经</h2>'
            + linked(f'<div class="r8-lenses"><article><h3>何以形成</h3><p>{history}</p><a href="atlas.html#{place}">到图册定位</a></article>'
                      f'<article><h3>救恩与圣约</h3><p>{covenant}</p><small>{confession}</small></article></div>')
            +'</section><section class="r8-section" id="clauses"><h2>逐条解读</h2>'
            +'<nav class="r8-jump" aria-label="逐条解读分组">'+''.join(f'<a href="#part-{i+1}">{title}</a>' for i,(title,_,_) in enumerate(groups))+'</nav>'
            +"".join(modules)+'<button type="button" class="r8-secondary" data-r8-all>展开本篇全部条目</button></section>'
            +f'<details class="r8-context"><summary>故事线、圣经神学与互动图解</summary>{guide}</details>'
            +f'<details class="r8-context"><summary>图标记忆索引</summary>{memory_map}</details>'
            + f'<details class="r8-context"><summary>在本页读完整原文</summary>{original}</details>'
            + f'<section class="r8-section"><h2>接着读</h2><div class="r8-quick">{previous}<a href="compare.html">{glyph("scale")}三经对读</a></div></section>')
    local=((key,"先读懂这份信经"),("clauses","逐条解读"))+tuple((f"part-{i+1}",g[0]) for i,g in enumerate(groups))+(
        ("lab-"+key,"互动图解"),("original-"+key,"完整原文"))
    return standard(old,page,name,matter,local,subsections=directory)


def retained(source,page):
    # Convert auxiliary pages to the shared chrome. Existing feature IDs and data stay intact.
    source=re.sub(r'<link rel="stylesheet" href="(?:styles|v2|study|v4|v5|v6|gt7)\.css(?:\?v=\d+)?">',"",source)
    source=source.replace("</head>",'<link rel="stylesheet" href="site-v8.css?v=8">'+scripts(("reading-v8",))+"</head>",1)
    source=re.sub(r"<body\b([^>]*)>",lambda m:'<body'+(m[1].replace('class="','class="r8 ',1) if 'class="' in m[1] else m[1]+' class="r8"')+'>',source,count=1)
    h=bounds(source,"header",r'class="topbar"')
    if h:
        source=source[:h[0]]+chrome(page,directory=page=="library.html",library=page=="library.html")+source[h[1]:]
    else:
        h=bounds(source,"nav",r'class="clean-nav"')
        if h:
            source=source[:h[0]]+chrome(page,directory=False)+source[h[0]:]
    # Keep compact local landmark navigation on the long atlas and theology pages.
    for old,new in (("把信经，放回真实世界。","历史、地图与文化"),
                    ("十个现场，抓住真实的因果","十个历史现场"),
                    ("先看关系，再看真实位置","历史地理与现代底图")):
        source=source.replace(old,new)
    source=source.replace("</main>",footer()+"</main>",1)
    return reframe_settings(source)


def links(doc,page,targets):
    local=set(re.findall(r'\bid="([^"]+)"',doc))
    def route(match):
        stem, fragment = match[1],match[2]
        if not stem and fragment in local:
            return match[0]
        if fragment not in targets:
            return match[0]
        endpoint, anchor = targets[fragment]
        return f'href="{("#"+anchor) if endpoint==page else endpoint+"#"+anchor}"'
    return re.sub(r'href="(index\.html)?#([^"]+)"',route,doc)


def enrich_v8(root):
    out=root/"dist"
    old=(out/"index.html").read_text(encoding="utf-8")
    pages={"index.html":home(old)}
    for key in CREEDS:
        pages[key+"-study.html"]=creed(old,key)
    for file in ("atlas.html","background.html","library.html","reader-apostles.html","reader-nicene.html","reader-athanasian.html"):
        pages[file]=retained((out/file).read_text(encoding="utf-8"),file)
    comparison=trim_head(node(old,"section","comparison"))
    notes=trim_head(node(old,"section","difficulties"))
    pages["compare.html"]=standard(old,"compare.html","三经对读",
        intro_block("三经对读","","同一信仰的三种用途","scale",
             "从使徒信经认清救恩的骨架，从尼西亚信经辨明救主的神性，从亚他那修信经准确宣认三一与基督的两性。")
        +'<section class="r8-section" id="compare-structure"><h2>三经各回答什么</h2>'+comparison+'</section>'
        +'<section class="r8-section" id="compare-hard"><h2>容易混淆的难点</h2>'+notes+'</section>',
        (("compare-structure","结构与用途"),("compare-hard","难点辨析")))
    memory = trim_head(node(old,"section","memorize"))
    data = json.loads(fragment(old,"script","site-data"))
    payload = json.dumps({"originals":data["originals"]},ensure_ascii=False).replace("</","<\\/")
    pages["memorize.html"]=standard(old,"memorize.html","背诵工坊",
        intro_block("背诵工坊","","原文、朗读与主动回忆","book","先默述一段，再打开原文核对。需要时使用遮词、朗读及七日复习。")
        +'<nav class="r8-jump" aria-label="独立原文阅读版">'+''.join(f'<a href="reader-{k}.html">{n[0]}清读版</a>' for k,n in CREEDS.items())+'</nav>'
        +memory, (("memorize","原文与朗读"),("plan-days","七日复习"),("quiz","六题自测")),
        ("memorize-v8",), f'<script type="application/json" id="site-data">{payload}</script><div id="toast" class="toast" hidden role="status"></div>')
    sources=node(old,"section","sources")
    pages["sources.html"]=standard(old,"sources.html","来源与版本",intro_block(
        "来源与版本","","校核记录","book","六份正式中文认信文本采用 CCI《敬拜手册》所载版本。")
        +trim_head(sources),(("sources","来源与校验"),))
    # Maintain stable bookmarks and note URLs from the former single-page edition.
    targets={}
    always={"history":("atlas.html","evidence"),"geography":("atlas.html","atlas-geography"),
            "support":("background.html","covenant"),"creed-hub":("index.html","plan")}
    for page in ("apostles-study.html","nicene-study.html","athanasian-study.html","compare.html","memorize.html","sources.html"):
        for match in re.findall(r'\bid="([^"]+)"',pages[page]):
            if re.match(r"^(a\d\d|n\d\d|t\d\d|faq-\d+|apostles|nicene|athanasian|comparison|difficulties|sources|memorize|original-|lab-)",match):
                targets[match]=(page,match)
    targets.update(always)
    routes=json.dumps({k:f"{v[0]}#{v[1]}" for k,v in targets.items()},separators=(",",":"))
    pages["index.html"]=pages["index.html"].replace("</head>",'<script id="r8-bookmarks" type="application/json">'+routes+'</script><script src="bookmarks-v8.js" defer></script></head>',1)
    for name,doc in pages.items():
        rendered=links(doc,name,targets).replace("2026.12.01 · v7.0","2026.12.02 · v8.0").replace("v7.0","v8.0")
        (out/name).write_text(rendered,encoding="utf-8")
    search=[]
    for key,meta in CREEDS.items():
        page=key+"-study.html"
        search.append({"title":meta[0],"category":"深读","url":page})
        for item in re.finditer(r'<details class="r8-clause [^"]+" id="([^"]+)"><summary>.*?<h3>(.*?)</h3>',pages[page],re.S):
            search.append({"title":re.sub(r"<[^>]+>","",item[2]),"category":meta[0],"url":page+"#"+item[1]})
    for name,title in (("compare","三经对读与常见难点"),("atlas","时间线、历史地图与文化"),
                       ("background","圣经与圣约"),("memorize","背诵与自测"),("library","六份原典")):
        search.append({"title":title,"category":"专题","url":name+".html"})
    (out/"search-v8.json").write_text(json.dumps(search,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    (out/"site-v8.css").write_text("\n".join((out/name).read_text(encoding="utf-8") for name in CSS),encoding="utf-8")
    memory_script=(out/"app.js").read_text(encoding="utf-8").split("const reading=",1)[1].replace(
        "$('#print-all').onclick=()=>{document.body.classList.remove('reader-only');window.print()};","")
    helpers = ('const data=JSON.parse(document.querySelector("#site-data").textContent);\n'
               'const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s));\n'
               'const saved={get(k,d=null){try{return JSON.parse(localStorage.getItem("creeds-v1-"+k))??d}catch{return d}},'
               'set(k,v){try{localStorage.setItem("creeds-v1-"+k,JSON.stringify(v));return true}catch{return false}}};\n'
               'function toast(message){const box=$("#toast");box.textContent=message;box.hidden=false;clearTimeout(toast.timer);'
               'toast.timer=setTimeout(()=>box.hidden=true,3000)}\n')
    (out/"memorize-v8.js").write_text('(()=>{\n'+helpers+"const reading="+memory_script+"\n})();\n",encoding="utf-8")
