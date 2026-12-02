"""Connect the Scripture, creeds and confessions through six study routes."""
import json

from edition_v8 import CREEDS, E, glyph, intro_block, linked, standard


ICONS = {
    "sun": "M12 2v3m0 14v3M2 12h3m14 0h3M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2M16.5 12a4.5 4.5 0 1 1-9 0 4.5 4.5 0 0 1 9 0Z",
    "fire": "M12 2c1 5 5 6 5 8 1 0 2-1 2-3 3 4 3 9 0 12-4 4-12 3-15-2-2-4 0-7 3-9-1 3 0 4 1 5 3-3 4-7 4-11Z",
    "cross": "M10 3h4v5h5v4h-5v9h-4v-9H5V8h5z",
    "wind": "M3 8h13a2.5 2.5 0 1 0-2.5-2.5M2 12h18a2 2 0 1 1-2 2m-13 2h8a2.5 2.5 0 1 1-2.5 2.5",
    "water": "M12 2c-3 5-7 8-7 13a7 7 0 0 0 14 0c0-5-4-8-7-13Zm-4 14a4 4 0 0 0 4 3",
    "dawn": "M3 18h18M5 22h14M6 15a6 6 0 0 1 12 0M12 3v3m-9 3 2 2m14 0 2-2",
}


def topic_icon(key):
    return ('<svg class="r9-topic-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'<path d="{ICONS[key]}"/></svg>')


def tile(route, url):
    return (f'<a class="r9-topic" data-tone="{E(route["tone"])}" href="{E(url)}">'
            f'<span>{topic_icon(route["icon"])}</span><strong>{E(route["title"])}</strong>{glyph("arrow")}</a>')


def atlas_relation():
    return ('<section class="r9-atlas-link" aria-labelledby="atlas-link-title">'
            '<h2 id="atlas-link-title">在地图上读信经</h2>'
            '<p>按主题回看罗马的洗礼认信、325 年的尼西亚争论，以及以弗所与迦克墩对中保的辨析。</p>'
            '<a href="atlas.html#atlas-cases">历史案例与地图 ↗</a></section>')


STEPS = (
    ("bible", "圣经脉络", "book"),
    ("history", "历史现场", "map"),
    ("creeds", "三经对读", "scale"),
    ("covenant", "圣约与实践", "shield"),
)


def route_sections(route, docs):
    key = route["id"]
    bible = '<ol class="r9-story">'+"".join(f'<li><b>（{E(ref)}）</b><p>{E(text)}</p></li>' for ref,text in route["bible"])+'</ol>'
    location, historical_context, anchor = route["history"]
    history = (f'<p><strong>{E(location)}</strong></p><p>{E(historical_context)}</p>'
               f'<a href="atlas.html#{E(anchor)}">地图与文化背景 {glyph("arrow")}</a>')
    compare = []
    for (creed, meta), (anchor, quote, explanation) in zip(CREEDS.items(), route["creeds"], strict=True):
        original = docs[creed]["sections"][0]["text"]
        if quote not in original:
            raise ValueError(f"{key}: {creed} 引文未能在指定 CCI 全文中逐字定位")
        compare.append(f'<li><a href="{creed}-study.html#{E(anchor)}">{E(meta[0])}</a>'
                       f'<blockquote>「{E(quote)}」</blockquote><p>{E(explanation)}</p></li>')
    forms = []
    for doc, number, label in route["forms"]:
        record = docs[doc]["sections"][number-1]
        if doc == "heidelberg" and not record["title"].startswith(f"{number}．"):
            raise ValueError(f"Incorrect Heidelberg anchor {number}")
        forms.append(f'<a aria-label="{E(label)}，{E(record["title"])}" href="library.html#{doc}-{number}">{E(label)}</a>')
    covenant = (f'<p>{E(route["covenant"])}</p><nav class="r9-forms" aria-label="联合信条原文">{"".join(forms)}</nav>'
                f'<p class="r9-practice"><strong>今日应用</strong> {E(route["application"])}</p>')
    return bible, history, '<ul class="r9-comparison">'+"".join(compare)+'</ul>', covenant


def study_route(route, docs):
    key = route["id"]
    steps = ''.join(f'<button type="button" data-r9-step="{key}-{part}" aria-controls="{key}-{part}" '
                    f'aria-pressed="false">{glyph(icon)}{name}</button>' for part,name,icon in STEPS)
    columns = ''.join(f'<section id="{key}-{part}" class="r9-evidence" tabindex="-1"><h3>{glyph(icon)}{name}</h3>{text}</section>'
                      for (part,name,icon),text in zip(STEPS,route_sections(route,docs),strict=True))
    source_links = [f'<a href="{E(docs[k]["sections"][0]["source"])}">{E(meta[0])}</a>' for k,meta in CREEDS.items()]
    source_links.extend(f'<a href="https://ccifellowship.org/books/i-belong/{E(day)}">{E(label)}</a>' for day,label in route["cci"])
    if key == "baptism":
        source_links.append('<a href="https://ccifellowship.org/books/book-of-praise/liturgical-forms/2">成人洗礼仪文</a>')
    return linked(
        f'<article class="r9-route" id="thread-{key}" data-tone="{E(route["tone"])}"><header>'
        f'<span class="r9-route-icon">{topic_icon(route["icon"])}</span><div><h2>{E(route["title"])}</h2>'
        f'<p>{E(route["question"])}</p></div></header><p class="r9-thesis">{E(route["thesis"])}</p>'
        f'<nav class="r9-trail" aria-label="{E(route["title"])}步骤" hidden>{steps}</nav><div class="r9-route-columns">{columns}</div>'
        f'<details class="r9-recall"><summary>{glyph("spark")}闭卷回想 · {E(route["recall"])}</summary>'
        f'<p>{E(route["answer"])}</p></details><div class="r9-article-sources">{"".join(source_links)}</div></article>')


def connections(old, routes, docs):
    toc = [(f'thread-{r["id"]}',r["title"]) for r in routes]
    sub = {f'thread-{r["id"]}': [(f'{r["id"]}-{part}',name) for part,name,_ in STEPS] for r in routes}
    overview = ('<section id="route-map" class="r9-overview"><h2>选择一条主线</h2><div class="r9-topic-grid">'
                +''.join(tile(r,'#thread-'+r["id"]) for r in routes)+'</div></section>')
    title = intro_block("经文与信经", "教会为什么这样认信？", "六条经文主线", "spark",
                        "先看神怎样在历史中成就救恩，再读教会如何在具体争议中表达这信仰。每条主线可沿经文、历史、三经和圣约依次查考。")
    tail = ('<footer class="r9-source-note"><h2 id="route-source-notes">释读与出处</h2>'
            '<p>中文认信短引逐字取自 CCI《敬拜手册》2015 版。引文外的括号、标引和说明用于研读。'
            '历史年代的证据与成文不确定之处见图册。圣经是教义的规范，信经和归正信条是教会对圣经的认信。</p>'
            '<a href="sources.html">完整来源与版本</a></footer>')
    return standard(old,"connections.html","经文与信经",title+overview+
                    ''.join(study_route(r,docs) for r in routes)+atlas_relation()+tail,
                    [("route-map","主题地图"),*toc,("route-source-notes","释读与出处")],subsections=sub)


def enrich_v9(root):
    out = root/"dist"
    routes = json.loads((root/"content/connections-v9.json").read_text(encoding="utf-8"))
    corpus = json.loads((root/"content/fulltexts.json").read_text(encoding="utf-8"))
    docs = {d["key"]:d for d in corpus["documents"]}
    reference_links = ('<section class="r9-source-note" id="reference-studies"><h2>参考研读站</h2>'
                       '<p>CCstudy 的分级目录有助于在长文中定位，GROKstudy 的主题地图把全景与细节相连。'
                       '本站将这些阅读方法用于六条信经经文主线。</p>'
                       '<a href="https://07-je-cc-love-personal-20260918.github.io/bible-reformed-overview-CCstudy/index.html">CCstudy 全书导览</a> · '
                       '<a href="https://07-je-grok-love-personal-20260928.github.io/whole-bible-study-continental-GROKstudy/index.html">GROKstudy 全书导览</a></section>')
    home_routes = ('<section id="themes" class="r8-section r9-overview"><h2>沿着六条经文主线串读</h2>'
                   '<p>把经文、历史争点与三份信经的措辞放在同一个问题下查考。</p><div class="r9-topic-grid">'
                   +''.join(tile(r,"connections.html#thread-"+r["id"]) for r in routes)
                   +'</div></section>')
    (out/"connections.html").write_text(connections((out/"compare.html").read_text(encoding="utf-8"),routes,docs),encoding="utf-8")
    by_creed = {
        "apostles-study.html": ("creation","baptism","resurrection"),
        "nicene-study.html": ("creation","son","spirit"),
        "athanasian-study.html": ("son","mediator","resurrection"),
    }
    for path in out.glob("*.html"):
        html = path.read_text(encoding="utf-8")
        if path.name == "index.html":
            html = html.replace("<!-- GTstudy topic routes -->",home_routes)
        if path.name == "sources.html":
            html = html.replace('<footer class="r8-footer">',reference_links+'<footer class="r8-footer">',1)
        if path.name in by_creed:
            related = ('<div class="r9-creed-threads"><strong>相关经文主线</strong><div class="r9-topic-grid">'
                       +''.join(tile(r,'connections.html#thread-'+r["id"]) for r in routes if r["id"] in by_creed[path.name])
                       +'</div></div>')
            marker = '</section><section class="r8-section" id="clauses">'
            html = html.replace(marker,related+marker,1)
        if path.name in {"compare.html","background.html","atlas.html"}:
            jump = ('<section class="r9-atlas-link"><h2>经文与信经同读</h2><p>沿六条主题线查看圣经脉络、教会的历史回应与欧陆改革宗的解释。</p>'
                    '<a href="connections.html">查看六条主线 ↗</a></section>')
            tail = '<footer class="r8-footer">'
            if tail not in html:
                tail = "</main>"
            html = html.replace(tail,jump+tail,1)
        html = html.replace("GTstudy v8.0","GTstudy v9.0").replace('reading-v8.js?v=8','reading-v8.js?v=9')
        html = html.replace("</head>",'<link rel="stylesheet" href="connections-v9.css?v=9"><script src="connections-v9.js?v=9" defer></script></head>',1)
        path.write_text(html,encoding="utf-8")
    search_file = out/"search-v8.json"
    index = json.loads(search_file.read_text(encoding="utf-8"))
    index.extend({"title":r["title"],"category":"经文主线","url":"connections.html#thread-"+r["id"]} for r in routes)
    search_file.write_text(json.dumps(index,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
