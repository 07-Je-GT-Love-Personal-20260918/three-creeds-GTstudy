# 三大信经深读 · GTstudy V11

**three-creeds-20261204-v11-GTstudy** · 2026-12-04 · v11.0.0

## 公开部署

| 平台 | 地址 | 状态 |
| --- | --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/three-creeds-GTstudy/ | 2026-12-04 已核对 |
| Surge | https://three-creeds-20261204-v11-gtstudy.surge.sh/ | 2026-12-04 已核对 |
| Vercel | https://three-creeds-20261204-v11-gtstudy.vercel.app/ | 2026-12-04 已核对 |

源码仓库：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy

这是原仓库的重命名，编号仍为 **1423064988**；提交历史、权限、恢复标签与仓库密钥保留。稳定仓库名包含主题与GTstudy，部署版本名另含日期与版本号。

## V11 · 2026-12-04

- 六份指定原文各有独立阅读页。三份信经按原有自然段定位，比利时按 37 条定位，海德堡按 52 主日及 129 问定位，多特按四部分及 63 个文本单元定位。原文、脚注与经文出处可连续阅读，条文目录可折叠。
- 每篇结构图按自然段、条、问或文本单元的数量显示比例，点击可跳到对应原文。全篇与分段导读用可展开区呈现。原典总览加上三一与中保、称义与感恩、教会与圣礼三条对读路径。
- 支持干净打印。指定中文正文可在六份独立页和原来的汇编库逐条核对。[CCI 核验](qa/v11-source-recheck.json) · [上线记录](deployment.json)
- [V10 固定恢复点](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v10.0.0-20261203)保存此前源码和验收记录。

### V11 验收 · 2026-12-04

- 用八种 Edge 视口复测 18 页，覆盖 320×700 到 1920×1050。重复打开合订本目录和独立页条目，检查结构图、深链接与清读正文。打印模式实测保留海德堡 129 问全文，隐藏结构图和导读控件。[布局](qa/v11-layout-report.json) · [Pages](qa/v11-pages-report.json) · [Surge 原文与图解专项](qa/v11-surge-readers-report.json) · [Vercel](qa/v11-vercel-report.json)
- 三站各核对 38 项构建文件。六份合订原文和六篇独立原文逐单元校验，共 232 个 CCI 单元。忽略排版空白，字词和标点一致。三站另实测《和合本修订版 2010》弹窗，包括海德堡第 1 问的【罗14:7–9】。[公开文件](qa/v11-public-report.json) · [原文复核](qa/v11-source-recheck.json) · [经文实测](qa/v11-scripture-report.json)
- 网站构建提交为 `13e955f`。GitHub Pages 与 Surge 由仓库发布，Vercel 经已登录命令行发布。[上线记录](deployment.json) · [V11 固定源码与验收](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v11.0.0-20261204)

## V10 · 2026-12-03

- 首页先呈现三份信经。每份各有图标、记忆词、深读和清读入口。圣经全景、原有六条主线及延伸专题在三经之后。
- 四套阅读主题重配。移除大横幅，左上保留无文字的全站目录图标，当前展开的条目移至目录首段。宽屏以横向并列和时间轨呈现，窄屏按关系换行。
- 三篇深读增补十二个历史坐标、九个教义辨析和三一与道成肉身的并排图。新设「辨析工坊」，通过六道问题回查经文、古教会处境、圣约与联合信条。
- 两个参考站本轮复核 114 个可访问页面。详见 [V10 复研记录](qa/v10-reference-review.md)。原有历史图册、实际地图、六份原典和三份清读版均可从全站目录进入。
- [V9 固定恢复点](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v9.0.0-20261202)和 [本次部署记录](deployment.json)。

### V10 验收 · 2026-12-03

- 在 Edge 以 320×700 至 1920×1050 的八种视口检查全部 15 页。重复切换目录层级、逐条展开和教义辨析，核对导航、弹窗与正文边界。图册短片实测可播放，在线底图遇阻时本地地图仍可读。[布局](qa/v10-layout-report.json) · [Pages](qa/v10-pages-report.json) · [Surge](qa/v10-surge-report.json) · [Vercel](qa/v10-vercel-report.json)
- 三站各比对 33 项文件。六份指定中文文本与 CCI 155 个来源页重新核对，232 个单元在忽略排版空白后差异为零。旧版和新版引用处均实测了《和合本修订版 2010》单节、节段及跨章弹窗。[公开文件](qa/v10-public-report.json) · [CCI 原文](qa/v10-source-recheck.json) · [经文弹窗](qa/v10-scripture-report.json)
- 网站构建提交为 `d96b68d`。GitHub Pages 与 Surge 由仓库发布，Vercel 经已登录命令行发布。[上线记录](deployment.json) · [V10 固定源码与验收](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v10.0.0-20261203)

## V9 · 2026-12-02

- 新增「经文与信经」。创造与护理、独生子、一位中保、圣灵与教会、洗礼、复活审判六条主线，每条依次读圣经脉络、历史现场、三经文本、圣约与实践。可以查看引文对应的原条目、历史地点和联合信条，再闭卷回想。
- 首页把六条主线布置成可跳转的图标地图。深读页和主题页的目录可切换一级、章节与全部，随阅读高亮当前位置。保留四套配色、夜读、背诵、个人标记、历史图册和三份清读原文。
- 两个全书导览的结构与交互研究见 [参考站研读记录](qa/v9-reference-review.md)。指定中文引文从 CCI 原典逐字抽取并在构建时验证。
- [V8 固定恢复点](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v8.0.0-20261202)保留上一版源码与验收。V9 部署状态见 [deployment.json](deployment.json)。

### V9 验收 · 2026-12-02

- 14 页在 Edge 的八种视口测试，范围从 320×700 到 1920×1050。复测顶部标签边界、三级目录、四步串读、笔记和闭卷回想。图册实测短片播放及在线底图不可达时读本地地图。[本地布局](qa/v9-layout-report.json) · [Pages](qa/v9-pages-report.json) · [Surge](qa/v9-surge-report.json) · [Vercel](qa/v9-vercel-report.json)
- 三站各比较 30 项文件。重新核查 CCI 155 个来源页面，指定中文正文 232 个文本单元在忽略排版空白后零差异。18 段短引在构建时逐字核验，主题页的 15 个 CCI 资料链接另外核验。[公开文件](qa/v9-public-report.json) · [CCI 核验](qa/v9-source-recheck.json)
- 三站均实测《和合本修订版 2010》弹窗。覆盖【罗9:11】、【约壹1:5—2:2】跨章和主题页的【创1:1–3】。[经文弹窗](qa/v9-scripture-report.json)
- 三站构建对应提交 `fb15647`。GitHub Pages 在同一提交第二次发布成功，Surge 由仓库自动发布，Vercel 经已登录命令行发布。[部署记录](deployment.json) · [V9 固定源码与验收](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v9.0.0-20261202)

## V8 · 2026-12-02

- 学习首页集中呈现全书脉络和三篇入口。每篇按核心问题、历史与圣约、分组释义、互动图解和原文排列。比较、图册和背诵各有独立页面。
- 逐条解读可单条或整篇展开。旧首页锚点仍能转到对应篇目，原有笔记可定位。出处集中在页末及来源页。
- 重做墨蓝纸页、雾海、紫灰、暖砂四套配色，配夜读、字号设置和统一线形图标。目录可收起，阅读设置在对话框中操作。
- 首页只载入首页需要的样式与交互。地图、朗读和笔记工具在相关页面可用。动效使用原生滚动、用户触发及系统减少动态偏好。
- [V7 固定恢复版](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v7.0.0-20261201)保留改版前的源码。恢复时可从该标签建立分支。

### V8 验收 · 2026-12-02

- Edge 用 320 至 1920 像素的八种视口检查全部 13 页，并重复操作目录、逐条解读、记忆图、标记和弹窗。三个公开入口另用 390 和 1440 像素视口复测。手机视口实测 24 秒短片可播放，外部底图请求全部失败时，本地地图和重试按钮仍可用。[布局与交互](qa/v8-layout-report.json) · [Pages](qa/v8-pages-report.json) · [Surge](qa/v8-surge-report.json) · [Vercel](qa/v8-vercel-report.json)
- 三站各核对 27 项公开资源与本地构建一致。CCI 的 155 个来源页与六份指定中文文本共 232 个单元重新比对，忽略排版空白后零差异。三站均实测《和合本修订版 2010》的【罗9:11】与【约壹1:5—2:2】跨章读取。[线上文件](qa/v8-public-report.json) · [CCI 文本](qa/v8-source-recheck.json) · [经文弹窗](qa/v8-scripture-report.json)
- 对照 V7，首页冷载入传输量从约 566 kB 降到 49 kB。390 像素视口各测五次，在模拟 1.6 Mbps 下载、80 ms 延迟及四倍 CPU 降速下，首次内容绘制中位数从 2.28 秒降到 0.54 秒。[限速对照](qa/v8-network-report.json) · [本机对照](qa/v8-performance-report.json)
- 网站构建对应提交 `aee6f90`。GitHub Pages 和 Surge 由仓库自动发布，Vercel 此版经已登录的命令行发布。[部署记录](deployment.json) · [V8 固定源码与验收记录](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v8.0.0-20261202)

## V7 · 2026-12-01

- 首页与原典库加入可隐藏的分级目录。总览与三篇深读、历史图册、神学背景和六份原典导航分别加入五种图标记忆视图。点击图标可跳到对应章节。
- 图册补充洗礼、圣子的神性与中保的两性三个读图案例，可串读地区、早期文献、圣经与联合信条。经文仍用《和合本修订版 2010》弹窗。
- 选中文句后可一键使用核心、分辨、待复习三套组合标记。收起右下角半透明单列导航即可通栏阅读。出处及版本说明集中在各阅读页的底部。
- 以 GTstudy v6 为底稿。[V6 固定版](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v6.0.0-20261130)保存更新前的代码和验收记录，可从该标签建立恢复分支。

### V7 验收 · 2026-12-01

- Edge 以 320、375、430、768、1024、1440、1920 像素七种视口检查七页。重复测试目录、五种记忆视图、纵列导航、历史图解和标记保存。模拟在线图块全部失效时，本地地理示意仍可读。图册的 24 秒短片已实测可播放。[布局与交互](qa/v7-browser-report.json)
- 三个正式入口各核对 16 项文件与六份原典的 232 个文本单元。未登录浏览器分别在 390 和 1440 像素复测三个入口，实际打开【罗9:11】并测试【约壹1:5—2:2】的跨章切换。[线上文件与原文](qa/v7-public-report.json) · [经文测试](qa/v7-verse-report.json)
- 已验收的网站内容提交为 `ccc35d3`。Vercel v7 域名已登记为正式生产入口。[平台发布记录](deployment.json) · [V7 固定源码](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v7.0.0-20261201)

## V6 · 2026-11-30

- 首页、历史地图、延伸阅读与原文库中的经文标记可点击。在页面内读《和合本修订版 2010》繁体上帝版，重复点击、关闭按钮或 Escape 可收起。跨章引用提供章选择。三份清读页保留。
- 经文弹窗按需显示[信望爱提供的《和合本修订版 2010》](https://bible.fhl.net/new/read.php?TABFLAG=0&VERSION=rcuv&chap=9&chineses=%E7%BE%85&sec=11#9:11)，并提供[香港圣经公会的繁体上帝版整章](https://rcuv.hkbs.org.hk/RCUV2/ROM/9/)直达入口。经文 © 2006、2010 香港圣经公会。本站从经文来源实时读取，服务暂时无法载入时可使用弹窗下方的独立入口。
- 历史地图增加「地理与认信」模块，把罗马与阿奎莱亚、尼西亚与君士坦丁堡、迦克墩与拉丁西方接到洗礼、敬拜及中保三个研读主题。每组可定位、展开研读，并配三步记忆流程。
- 滚动进度按可滚动高度变化时重新测量，减少滚动期间的布局读取。影片、在线底图与新增经文面板保留按需加载。
- [V5 固定恢复版](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v5.0.0-20261114)及此前版本可随时检出。细化释义采用已列出的 CCI 及其余来源选读。

### V6 验收（2026-12-01）

- 公开站点各核对 30 项资源，并核对六份原典的 232 个单元。2026-11-30 复查对照的 155 个 CCI 网页，忽略排版空白后，232 个单元的字词和标点差异为 0。
- 三站均用手机视口打开【罗9:11】并重复点击收起，再用【约壹1:5—2:2】核对跨章切换和经节边界。桌面浏览器用 320–1920 像素的七种视口检查七个页面，并重复展开地图、历史图解、视频和导航。测试记录见 [布局与交互](qa/v6-layout-report.json)、[线上浏览器](qa/v6-live-report.json)、[公开资源及原文](qa/v6-public-report.json)、[CCI 来源核对](qa/v6-source-recheck.json)。
- [V6 固定发布版](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v6.0.0-20261130)保存验收源码和报告。网站内容提交为 `3fa0e44`，发布记录见 [deployment.json](deployment.json)。

## V5：年代证据、地图择源与笔记复习

- 历史地图页增加九个历史节点、六条圣经与圣约研读链、三信经比较表、原创 24 秒无声中文字幕短片及文字版。历史与神学释义附 16 个来源，与 CCI 原文分开显示。
- 本地历史示意不依赖地图商。手动可选 Esri 街道、地形、影像、OpenStreetMap 街道及 NASA NOAA-20 VIIRS 日期观测；自动模式在当前源完全无响应时依次换源。地图可收起、重试；影像可能缺测，不代表直播。
- 「核心／分辨／待复习」标记预设、独立划线色及分类筛选；旧格式仍可导入，原文不受标记改写。跨域移动笔记请先导出再导入。
- 视频不预载，离屏暂停；原生滚动、局部渲染及减少动态效果设置保留。七个页面的地址、书签和清读入口保持可用。
- V4 保留在 [固定发布版 v4.0.0-20261024](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v4.0.0-20261024)，可下载源码或从该标签建分支恢复。旧 Surge 与 Vercel 网址仍可进入持续更新的版本。
- 2026-11-14 复核 CCI 155 个来源链接与 232 个原文单元，忽略排版空白后零差异。史料拓展是有针对性的选读，未宣称已研读 CCI 全站所有内容。

### V5 验收（2026-11-16）

- 三站各 28 项资源全部返回成功；六套原典每站各 232 单元一致。线上复测短片播放、地图定位、主题与笔记保存。
- Edge 本地浏览器覆盖 320、375、430、768、1024、1440、1920 像素视口，逐页检查，反复展开历史、图解和导航，验证地图失败择源与重试、笔记样式和筛选。
- 图块测试为 Esri 三组及 NASA 各一张真实样例；OpenStreetMap 回退与网络故障使用模拟请求。生产资源记录见 `qa/v5-public-report.json`，交互及布局记录见 `qa/v5-live-report.json` 和 `qa/v5-layout-report.json`。
- 固定发布：[V5 源码快照](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v5.0.0-20261114)。

## V4：历史 · 地图 · 文化（2026-10-24）

- 新增 `atlas.html` 独立学习页：三条概念示意、11个地理标记、10个历史文化现场、五步故事演示、希腊语与拉丁语表达对照。15项史料链接随条目列出。强调325/381/451年的文本层次、作者与传统名称的区别；南高卢仅为可能形成区域。
- 本地Natural Earth地理图与示意图不依赖外部地图服务。现代地图点击后才加载，本地保存Leaflet 1.9.4及许可证，底图采用Esri World Street Map，并提供OpenStreetMap切换、故障提示和外部链接。地图可拖动缩放，现代底图不代表古代疆界或实时卫星影像，不能保证任何服务在全球所有网络均可连接。
- 初始页面无外部资源请求；删除Google字体导入，使用本机字体。减少大面积模糊，离屏装饰动画暂停，阅读位置延迟保存，进度条采用合成变换，保留浏览器原生滚动。大型原典库按可见区域渲染。
- 全站右下角收起式导航：返回、前进、顶部、底部、主页、历史地图。笔记支持快速选色、字色、实时样式预览、整段区块及搜索；旧笔记格式和存储键保留。
- [地图页](https://three-creeds-20261024-v4-gtstudy.surge.sh/atlas.html)。原Surge地址继续更新V4作为兼容入口，原域名的浏览器笔记仍保留；换域名时需导出再导入，不能自动跨域同步。
- V3已固定于标签 `v3.0.0-20261021-preserved-20261024`；V2固定发布版继续保留。全文源文件未变更。

性能对照见 `qa/v4-performance-report.json`：同机手机视口，模拟字体样式表延迟2000ms时，首屏内容绘制V3约2660ms、V4约648ms；本次滚动帧间隔P95约14ms与7ms。仅是受控单次对照，不承诺所有设备的固定性能。真实Esri视口10张图块已加载；全断网回退使用请求拦截测试，不抓取OSM图块。

底图及工具说明：[Leaflet下载与本地部署](https://leafletjs.com/download.html)、[Esri底图服务元数据](https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer)、[OSM图块政策](https://operations.osmfoundation.org/policies/tiles/)。不预取或打包OSM在线图块；本地图使用独立的Natural Earth公版轮廓。

## V3 功能（完整保留）

- 四套一键切换配色：林间纸页、海盐晴蓝、葡萄暮紫、琥珀书灯；每套支持夜读并记住偏好。
- 38组原创核心笔记，每组突出核心主张、必须分清的边界、三步推论与闭卷回忆。内容围绕三份信经，延伸背景保留在辅助页。
- 三层救恩论证卡片、逐步突出动画、原创SVG图标、五个误区与指定信经原句对照表。保留历史地图、时间线、故事演示、三经比较与互动教义图解。
- 个人标记支持加粗、五种字体色、底纹色、实线及虚线下划线；可叠加样式、附笔记、编辑、删除、定位、隐藏、导出和导入。
- 个人笔记保存在当前浏览器、当前站点，不上传服务器。换域名或设备请先导出再导入；清理浏览器数据可能清除笔记。
- 三份清洁版默认隐藏个人标记，需要时手动显示。文字与正文文件不被个人标记改写。
- 桌面正文22px、原典24px；手机正文约21–22px、原典22px。首页可调18–30px；目录可隐藏，表格在手机纵向展开。
- 动效可关闭，并尊重系统减少动态效果设置。朗读使用设备语音能力，中文声音取决于设备。

## 正文与来源

六份指定中文正文来自 [CCI《敬拜赞美手册》](https://ccifellowship.org/books/book-of-praise) 对应章节。用户提供2015版PDF并明确确认已获公开使用许可。译文版权归原权利人；公开保存不意味着译文重新获得开源许可。

`content/fulltexts.json` 与V2固定版本完全相同。包括三经各1单元、比利时37条、海德堡129问、多特59条正面条款及4组驳谬，共 **232单元**。指定网页及PDF未收其他版本所附的独立多特结语，不混入其他译本。这里的“原文”指指定中文译文，不是希腊或拉丁原典。

2026-10-21重新访问155个去重来源页面，全部HTTP 200；232单元逐字核对，忽略Unicode排版空白后，字词及标点差异为0。报告见 `qa/v3-source-recheck.json`。每次构建另核对正文SHA-256。原典、来源引文与原创释义分别标识。

解释依托页面列出的古代史料和改革宗官方资料。按欧陆改革宗解释，但不将16世纪信条特定解释自动倒推为所有古代作者的意图；例如“降在阴间”说明海德堡44问的解释地位。没有声称穷尽CCI全站文章。

地理图使用Natural Earth公版底图；坐标为近似定位，不是古代疆界。插图与图标为原创SVG。图解表达教义语句关系，不把几何图形当作神本体的构造。

## 页面

| 页面 | 用途 |
| --- | --- |
| atlas.html | 历史、地图、文化与五步故事 |
| index.html | 圣经整体叙事、三份信经阅读路径与入口 |
| connections.html | 六条经文主线、三经并读、圣约应用与闭卷回想 |
| discernment.html | 六道教义辨析、论证与闭卷复述 |
| apostles-study.html | 使徒信经的历史、圣约与逐条解读 |
| nicene-study.html | 尼西亚信经的历史、圣约与逐条解读 |
| athanasian-study.html | 亚他那修信经的历史、圣约与逐条解读 |
| compare.html | 三份信经的异同、历史争点与释义对照 |
| memorize.html | 三份全文背诵、遮词与问答 |
| sources.html | 信经、史料、解读与译文版本出处 |
| reader-apostles.html | 使徒信经清洁阅读版 |
| reader-nicene.html | 尼西亚信经清洁阅读版 |
| reader-athanasian.html | 亚他那修信经清洁阅读版 |
| library.html | 六份正式原典完整展开 |
| reader-belgic.html | 《比利时信条》37 条原文及分段导读 |
| reader-heidelberg.html | 《海德堡要理问答》52 主日、129 问原文及分段导读 |
| reader-dort.html | 《多特信经》四部分原文，含正面条文与驳谬 |
| background.html | 圣经神学、圣约神学及三项联合信条互证 |
| text-verification.json | 正文来源与校验信息 |
| text-comparison.md | PDF与网页版本差异 |

## 版本与恢复

| 版本 | 说明 |
| --- | --- |
| V1 · 2026-10-17 | 初版三经研究、六份正文与三平台发布 |
| V2 · 2026-10-17 | 三经主线、大字号、图解、互动、故事线和清洁阅读页 |
| V2固定版 · 2026-10-21 | 保留V2验收源提交eba2811，标签与完整ZIP供恢复 |
| V3 · 2026-10-21 | 四套主题、38组核心笔记、个人多样标记、闭卷回忆与新版部署 |
| V4 · 2026-10-24 | 历史地图与文化独立页、底图切换、浮动导航 |
| V5 · 2026-11-14 | 地图自动回退、历史研读链、短片及标记预设 |
| V6 · 2026-11-30 | 地理与认信模块、《和合本修订版 2010》经文弹窗及滚动优化，2026-12-01 完成三站验收 |
| V7 · 2026-12-01 | 分级目录、可切换的图标记忆图、三个历史读图案例、快捷标记、单列导航及页末版本说明 |
| V8 · 2026-12-02 | 十三页阅读架构、四套新主题、独立逐条解读及首页轻量化 |
| V9 · 2026-12-02 | 六条经文主线、十八段信经原文短引、三级目录与主题图标地图 |
| V10 · 2026-12-03 | 三经首屏、羊皮暖墨主题、当前板块置顶目录、十二历史坐标与辨析工坊 |
| V11 · 2026-12-04 | 六篇独立全文、比例结构图、逐段导读和三条主题对读 |

[V2固定发布版及完整源码ZIP](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v2.0.0-20261017-preserved-20261021)。恢复说明见 `releases/v2-preserved-20261021.md`。建议从标签建立新分支，不覆盖未保存修改：

```sh
git switch -c restore-v2 v2.0.0-20261017-preserved-20261021
```

V2曾部署在Netlify；该历史站点不作为本轮V3发布地址。

## 开发、部署与检查

静态网站，构建只需Python 3.10+：

```sh
python build.py
python -m http.server 4173 -d dist
```

阅读页面由 `build.py` 生成。六条主线的原创内容在 `content/connections-v9.json`，页面装配在 `edition_v9.py`，六份指定中文文本在 `content/fulltexts.json`。图册、清读版、样式和互动沿用相关版本模板。

推送 `main` 自动发布 GitHub Pages 和 Surge。Vercel 可在链接原项目的目录中，按 [镜像发布任务](.github/workflows/mirrors.yml) 将检验过的 `dist` 打包后执行 `vercel deploy --prebuilt --prod`。要启用 Vercel 自动发布，需在 GitHub Actions Secrets 中配置有效的 `VERCEL_TOKEN`，并将 Actions Variable `VERCEL_AUTODEPLOY` 设为 `true`。

检查覆盖320/390/820/1440/1920px宽度、横向溢出、标题遮挡、图片、原典、四套配色、夜读、主题持久化、叠加标记、笔记编辑、导出导入、跨阅读页标记、字号、地图、动画及背诵。证据保存在 `qa/`；线上核验以 `deployment.json` 为准。

## V3 历史上线核验（2026-10-21）

Pages任务39540869984与Surge任务39540870145均成功，发布内容提交为438871c。两站各18项公开资源全部HTTP 200；每站232个正文单元均无差异。线上主题切换、刷新保存与个人标记通过浏览器实测。该段为V3当时状态：Vercel曾受账号与连接限制。V4已解决，现通过Actions向固定Vercel项目发布。

V4检查报告：`qa/v4-report.json`（7页×4种宽度、断网回退、标记及导航）、`qa/v4-real-map-report.json`（真实Esri图块）、`qa/v4-performance-report.json`（受控性能对照）、`qa/v4-public-report.json`（三站公开资源及232单元核对）。

## V4 最终公开验收（2026-10-24）

发布源码提交：48975aa。Pages任务40041108007及Surge/Vercel任务40041108058均成功；Vercel生产部署状态READY。三个站点各24项资源全部HTTP 200，各站232个原文单元差异均为0。三站均实测主题切换及刷新保存、个人标记持久化、十个文化现场、五步故事、三组示意及地点导航，未发现控制台错误或手机横向溢出。旧Surge兼容入口也已核对为V4。

V3恢复发布页：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v3.0.0-20261021-preserved-20261024

V4固定版：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v4.0.0-20261024
