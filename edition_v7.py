"""V7 reading controls and compact study maps for the GTstudy edition."""
from html import escape as E
import re
from edition_v6 import Linker


def icon(name):
    paths = {
        "book": "M4 5h7l1 2 1-2h7v14h-7l-1 2-1-2H4zM12 7v14",
        "map": "m3 6 6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14m6-12v14",
        "fire": "M12 3c.4 4 6 6 6 11a6 6 0 0 1-12 0c0-3 2-4 3-6 0 2 1 3 2 3z",
        "shield": "m12 3 8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6zm-3 9 2 2 4-4",
        "cross": "M12 3v18M7 8h10",
        "link": "M10 14a4 4 0 0 0 6 0l3-3a4 4 0 0 0-6-6l-1 1m2 4a4 4 0 0 0-6 0l-3 3a4 4 0 0 0 6 6l1-1",
        "clock": "M12 6v6l4 2m5-2a9 9 0 1 1-18 0 9 9 0 0 1 18 0",
        "back": "m12 5-7 7 7 7M5 12h14",
        "forward": "m12 5 7 7-7 7M19 12H5",
        "top": "M5 4h14m-7 5v11m-5-6 5-5 5 5",
        "bottom": "M5 20h14M12 4v11m-5-5 5 5 5-5",
        "home": "m3 11 9-7 9 7M6 10v10h12V10m-8 10v-6h4v6",
        "dock": "M7 12h.01M12 12h.01M17 12h.01",
    }
    return ('<svg class="gt7-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[name]}"/></svg>')


MAPS = {
    "index": (
        ("正典", "book", "#panorama", "创造到新创造", "从应许到成全"),
        ("使徒", "map", "#apostles", "洗礼与福音叙事", "父 · 子 · 灵"),
        ("尼西亚", "fire", "#nicene", "圣子同质与圣灵神性", "受生 · 同质 · 敬拜"),
        ("亚他那修", "shield", "#athanasian", "一体三位与中保二性", "本质 · 位格 · 两性"),
        ("比较", "link", "#comparison", "三种表达各守什么", "叙事 · 定义 · 辨界"),
        ("背诵", "book", "#memorize", "按整篇和分段操练", "默述 · 核对 · 再述"),
    ),
    "atlas": (
        ("罗马", "map", "#culture-rome", "拉丁教会与入教认信", "洗礼 · 认信"),
        ("阿奎莱亚", "book", "#culture-aquileia", "鲁非努所记的地方信式", "地方措辞 · 共同内容"),
        ("尼西亚", "fire", "#culture-nicaea", "325年会议与圣子的神性", "受生 · 同质"),
        ("君士坦丁堡", "map", "#culture-constantinople", "381年会议与圣灵论传统", "赐生命 · 同受敬拜"),
        ("迦克墩", "shield", "#culture-chalcedon", "451年见证与一位二性", "同一位子 · 两性完整"),
        ("拉丁西方", "clock", "#culture-gaul", "拉丁教理与可能的南高卢处境", "西方 · 成文地未定"),
    ),
    "background": (
        ("全书", "book", "#panorama", "圣经神学贯通创造与成全", "认识救恩叙事"),
        ("圣约", "link", "#covenant", "应许、代表与归属", "恩典先行 · 信心领受"),
        ("信条", "shield", "#union", "三项联合信条与古教会认信", "安慰 · 公开认信 · 救恩"),
        ("操练", "cross", "#application", "把认信活在祷告与生活", "信心 · 感恩 · 顺服"),
    ),
    "library": (
        ("使徒", "map", "#apostles", "使徒信经", "洗礼 · 叙事"),
        ("尼西亚", "fire", "#nicene", "尼西亚信经", "同质 · 敬拜"),
        ("亚他那修", "shield", "#athanasian", "亚他那修信经", "一体三位 · 中保二性"),
        ("比利时", "book", "#belgic", "比利时信条", "公开认信 · 真教会"),
        ("海德堡", "link", "#heidelberg", "海德堡要理问答", "困苦 · 救赎 · 感恩"),
        ("多特", "cross", "#dort", "多特信经", "拣选 · 救赎 · 坚忍"),
    ),
    "apostles": (
        ("创造", "book", "#a01", "归属创造天地的父", "创造 · 护理"),
        ("救赎", "cross", "#a04", "道成肉身、受死与复活", "同一救主 · 历史实事"),
        ("施行", "fire", "#a08", "圣灵、教会与赦罪", "赦罪 · 相通"),
        ("盼望", "shield", "#a11", "身体复活与永生", "身体 · 新创造"),
    ),
    "nicene": (
        ("父", "book", "#n01", "独一的父创造万有", "有形与无形"),
        ("子", "cross", "#n02", "永恒受生并为我们降卑", "受生 · 同质"),
        ("灵", "fire", "#n10", "圣灵赐生命并同受敬拜", "生命 · 敬拜"),
        ("教会", "link", "#n13", "一教会、一洗礼与复活盼望", "教会 · 复活"),
    ),
    "athanasian": (
        ("本质", "shield", "#t02", "独一神性完整不分", "一神"),
        ("位格", "link", "#t05", "父、子、圣灵真实有别", "三位"),
        ("中保", "cross", "#t07", "同一位基督是真神真人", "一位 · 二性"),
        ("末日", "clock", "#t11", "身体复活与终末判断", "复活 · 审判"),
    ),
}

LENSES = (
    ("洗礼中的归属", "map", "罗马与阿奎莱亚", "鲁非努留下地方信式的见证。洗礼教导把创造、十字架和身体复活连成受洗者的盼望。", "太28:19；罗6:3–5。海德堡问23、69–70。", "#culture-aquileia"),
    ("谁使我们得救", "fire", "325年尼西亚", "约翰把一切被造之物放在藉道而成的一边。圣子的永恒受生与万物受造有别，敬拜他就是敬拜真神。", "约1:1–3；来1:1–4。比利时信条第10条。", "#culture-nicaea"),
    ("谁为我们受死", "cross", "451年迦克墩与拉丁西方", "受死的是同一位永恒的子，他按所取的人性受苦。两性的完整，使救主真实代表人并成全救赎。", "约1:14；来2:14–18。比利时信条第18–19条。", "#culture-chalcedon"),
)


def memory_map(key):
    buttons = "".join(f'<button type="button" data-gt-view="{mode}" aria-pressed="{str(i == 0).lower()}">{title}</button>'
                      for i, (mode, title) in enumerate((("fit", "一屏"), ("titles", "全称"), ("structure", "结构"),
                                                            ("story", "脉络"), ("keywords", "关键词"))))
    links = "".join(f'<li data-tone="{i % 3}"><a href="{href}" data-short="{E(short)}" data-title="{E(full)}" data-key="{E(cue)}">'
                    f'{icon(symbol)}<span>{E(short)}</span></a></li>'
                    for i, (short, symbol, href, full, cue) in enumerate(MAPS[key]))
    return ('<section class="gt7-memory" data-reading-map><h3>图标记忆地图</h3>'
            f'<div class="gt7-modes" role="group" aria-label="记忆地图视图">{buttons}</div>'
            f'<ol class="gt7-tiles" data-mode="fit">{links}</ol></section>')


def map_cases():
    cases = "".join(f'<article><h4>{icon(symbol)}{title}</h4><strong>{setting}</strong><p>{text}</p>'
                    f'<p class="gt7-evidence">{reference}</p><a href="{href}">查看历史地点 →</a></article>'
                    for title, symbol, setting, text, reference, href in LENSES)
    return ('<section id="atlas-cases"><h2>从地点读回福音</h2><div class="gt7-case-grid">' + "".join(Linker(cases).parts) + '</div>'
            '<p class="small"><a href="https://www.newadvent.org/fathers/2711.htm">鲁非努《使徒信经释义》</a> · '
            '<a href="https://sourcebooks.web.fordham.edu/basis/chalcedon.asp">迦克墩会议记录</a></p></section>')


def tree(block):
    matches = re.findall(r'<a\b[^>]*>.*?</a>', block, re.S)
    groups = []
    for match in matches:
        if 'class="sub"' not in match:
            groups.append([match, []])
        elif groups:
            groups[-1][1].append(match)
    controls = ('<div class="gt7-depth" role="group" aria-label="展开目录层级">'
                '<button type="button" data-depth="1">一级</button><button type="button" data-depth="2">二级</button>'
                '<button type="button" data-depth="3">三级</button><button type="button" data-depth="all">全部</button></div>')
    out = [controls]
    for i, (parent, children) in enumerate(groups):
        if not children:
            out.append(parent)
            continue
        title = re.sub(r'<[^>]+>', '', parent)
        buckets = [children[start:start+8] for start in range(0, len(children), 8)]
        chunks = []
        for j, bucket in enumerate(buckets):
            label = f"{j*8+1}–{j*8+len(bucket)}"
            chunks.append(f'<details data-level="3"><summary>条目 {label}</summary>{"".join(bucket)}</details>')
        out.append(f'<details class="gt7-branch" data-level="2"{" open" if i == 0 else ""}><summary>{title}</summary>'
                   + parent.replace('>', ' class="gt7-parent">', 1) + "".join(chunks) + '</details>')
    return ''.join(out)


def set_aside(doc, page):
    if page == "index":
        meta = re.compile(r'<div class="original-meta">.*?</div>', re.S)
        blocks = meta.findall(doc)
        doc = meta.sub("", doc)
        versions = '<details class="gt7-provenance"><summary>三份原文的版本说明</summary>'
        titles = ("使徒信经", "尼西亚信经", "亚他那修信经")
        for title, block in zip(titles, blocks):
            versions += '<h4>' + title + '</h4>' + re.sub(r'<br\s*/?>以下开始原创解读。', '', block)
        return doc.replace('</main>', versions+'</details></main>', 1)
    if page == "library":
        note = re.compile(r'<div class="note"><strong>版本与使用说明</strong>.*?</div>', re.S)
        found = note.findall(doc)
        doc = note.sub("", doc, count=1)
        metas = re.compile(r'<div class="original-meta">(.*?)</div>', re.S)
        docs = list(re.finditer(r'<article class="original-panel original-section" id="([^"]+)"><h3>(.*?)</h3>', doc))
        source_rows = metas.findall(doc)
        if len(docs) == len(source_rows):
            doc = metas.sub("", doc)
            rows = "".join(f'<li><a href="#{match[1]}">{match[2]}</a><div>{meta}</div></li>'
                           for match, meta in zip(docs, source_rows))
            found.append('<details><summary>按章节查找来源与校验值</summary><ul class="gt7-provenance-list">'+rows+'</ul></details>')
        return doc.replace('</main>', '<details class="gt7-provenance"><summary>来源、版本与说明</summary>'
                           + "".join(found) + '</details></main>',1)
    if page.startswith("reader-"):
        return re.sub(r'<footer class="original-meta">(.*?)</footer>',r'<details class="gt7-provenance"><summary>来源、版本与说明</summary><div class="original-meta">\1</div></details>',doc,count=1,flags=re.S)
    if page == "background":
        tips = re.compile(r'<div class="note(?: blue)?"><strong>(?:阅读约定：最高准则、历史见证与解释层次|编号是阅读坐标，不是逐字引文)</strong>.*?</div>', re.S)
        found = tips.findall(doc)
        doc = tips.sub("", doc)
        return doc.replace('</main>','<details class="gt7-provenance"><summary>来源、版本与说明</summary>'+''.join(found)+'</details></main>',1)
    return doc


def enrich_v7(root):
    for file in (root / "dist").glob("*.html"):
        page = file.stem
        doc = file.read_text(encoding="utf-8").replace("v6.0", "v7.0").replace("2026.11.30", "2026.12.01")
        doc = doc.replace("</head>", '<link rel="stylesheet" href="gt7.css?v=7"><script src="gt7.js?v=7" defer></script></head>',1)
        doc = set_aside(doc, page)
        doc = re.sub(r'(?=<button\b[^>]*\bid="mark-custom")', '<div class="gt7-note-presets" role="group" aria-label="一键标记">'
                          '<button type="button" data-gt-preset="core">◆ 核心</button>'
                          '<button type="button" data-gt-preset="distinction">◇ 分辨</button>'
                          '<button type="button" data-gt-preset="review">↻ 待复习</button></div>',doc,count=1)
        if page == "index":
            doc = re.sub(r'(<nav id="toc-links">)(.*?)(</nav>)', lambda m: m[1]+tree(m[2])+m[3], doc, count=1, flags=re.S)
            pos = doc.index('<section', doc.index('<main'))
            insert = memory_map(page)
        elif page == "library":
            doc = re.sub(r'(<input class="toc-search" id="lib-search"[^>]*>)(.*?)(</aside>)', lambda m: m[1]+tree(m[2])+m[3], doc, count=1, flags=re.S)
            pos = doc.index('<section class="chapter"', doc.index('<main'))
            insert = memory_map(page)
        elif page in ("atlas", "background"):
            pos = doc.index('<section', doc.index('<main'))
            insert = memory_map(page)
            if page == "atlas":
                doc = doc.replace('<section id="visual-lesson">', map_cases()+'<section id="visual-lesson">',1)
        else:
            pos = None
        if pos is not None:
            doc = doc[:pos] + insert + doc[pos:]
        if page == "index":
            for name in ("apostles", "nicene", "athanasian"):
                marker = re.search(r'<section\b[^>]*\bid="'+name+r'"[^>]*>',doc)
                if marker:
                    start = marker.end()
                    doc = doc[:start]+memory_map(name)+doc[start:]
        nav = re.search(r'<nav class="corner-nav".*?</nav>', doc, re.S)
        if nav:
            dock = nav[0]
            for action, symbol in (("back","back"),("forward","forward"),("top","top"),("bottom","bottom")):
                dock = re.sub(r'(<button[^>]*data-nav="'+action+r'"[^>]*>).*?(</button>)',lambda m:m[1]+icon(symbol)+m[2],dock,count=1)
            for target, symbol in (("index.html","home"),("atlas.html","map")):
                dock = re.sub(r'(<a href="'+re.escape(target)+r'"[^>]*>).*?(</a>)',lambda m:m[1]+icon(symbol)+m[2],dock,count=1)
            dock = dock.replace(">⌘</button>", ">"+icon("dock")+"</button>")
            doc = doc[:nav.start()]+dock+doc[nav.end():]
        file.write_text(doc, encoding="utf-8")
