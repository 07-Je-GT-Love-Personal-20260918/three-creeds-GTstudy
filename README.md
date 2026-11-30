# 三大信经深读 · GTstudy V6

主题：**使徒信经 · 尼西亚信经 · 亚他那修信经**。版本标识：**three-creeds-20261130-v6-GTstudy**（2026-11-30 · v6.0.0）。

## 公开部署

| 平台 | 地址 | 状态 |
| --- | --- | --- |
| GitHub Pages | https://07-je-gt-love-personal-20260918.github.io/three-creeds-GTstudy/ | 核对记录见 deployment.json |
| Surge | https://three-creeds-20261130-v6-gtstudy.surge.sh/ | 核对记录见 deployment.json |
| Vercel | https://three-creeds-20261130-v6-gtstudy.vercel.app/ | 核对记录见 deployment.json |

源码仓库：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy

这是原仓库的重命名，编号仍为 **1423064988**；提交历史、权限、恢复标签与仓库密钥保留。稳定仓库名包含主题与GTstudy，部署版本名另含日期与版本号。

## V6 · 2026-11-30

- 首页、历史地图、延伸阅读与原文库中的经文标记可点击。在页面内读《和合本修订版 2010》繁体上帝版，重复点击、关闭按钮或 Escape 可收起。跨章引用提供章选择。三份清读页保留。
- 经文弹窗按需显示[信望爱提供的《和合本修订版 2010》](https://bible.fhl.net/new/read.php?TABFLAG=0&VERSION=rcuv&chap=9&chineses=%E7%BE%85&sec=11#9:11)，并提供[香港圣经公会的繁体上帝版整章](https://rcuv.hkbs.org.hk/RCUV2/ROM/9/)直达入口。经文 © 2006、2010 香港圣经公会。本站从经文来源实时读取，服务暂时无法载入时可使用弹窗下方的独立入口。
- 历史地图增加「地理与认信」模块，把罗马与阿奎莱亚、尼西亚与君士坦丁堡、迦克墩与拉丁西方接到洗礼、敬拜及中保三个研读主题。每组可定位、展开研读，并配三步记忆流程。
- 滚动进度按可滚动高度变化时重新测量，减少滚动期间的布局读取。影片、在线底图与新增经文面板保留按需加载。
- [V5 固定恢复版](https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v5.0.0-20261114)及此前版本可随时检出。细化释义采用已列出的 CCI 及其余来源选读。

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
| index.html | 三经主线、38组深读、历史、地图、对比、背诵与笔记 |
| reader-apostles.html | 使徒信经清洁阅读版 |
| reader-nicene.html | 尼西亚信经清洁阅读版 |
| reader-athanasian.html | 亚他那修信经清洁阅读版 |
| library.html | 六份正式原典完整展开 |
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

主要源文件：`edition_v4.py`、`build.py`、`edition_v2.py`、`edition_v3.py`、`library.py`、模板及 `content/`。V3界面资源为 `dist/theme-init.js`、`dist/study.js`、`dist/study.css`。

推送 main 自动发布 GitHub Pages 和 Surge。Vercel 通过已登录的 CLI 发布，并验收公开域名；下一次可用已链接账号在仓库目录运行 `vercel deploy --prod`。Vercel 自动发布任务已保留，由组织管理员在 GitHub Actions Secrets 更新对本项目有效的 `VERCEL_TOKEN`、设置 Actions Variable `VERCEL_AUTODEPLOY=true` 后启用。原凭据被 Vercel 拒绝，现有会话也未获创建项目凭据、连接该仓库的权限。凭据不入库。

检查覆盖320/390/820/1440/1920px宽度、横向溢出、标题遮挡、图片、原典、四套配色、夜读、主题持久化、叠加标记、笔记编辑、导出导入、跨阅读页标记、字号、地图、动画及背诵。证据保存在 `qa/`；线上核验以 `deployment.json` 为准。

## V3 历史上线核验（2026-10-21）

Pages任务39540869984与Surge任务39540870145均成功，发布内容提交为438871c。两站各18项公开资源全部HTTP 200；每站232个正文单元均无差异。线上主题切换、刷新保存与个人标记通过浏览器实测。该段为V3当时状态：Vercel曾受账号与连接限制。V4已解决，现通过Actions向固定Vercel项目发布。

V4检查报告：`qa/v4-report.json`（7页×4种宽度、断网回退、标记及导航）、`qa/v4-real-map-report.json`（真实Esri图块）、`qa/v4-performance-report.json`（受控性能对照）、`qa/v4-public-report.json`（三站公开资源及232单元核对）。

## V4 最终公开验收（2026-10-24）

发布源码提交：48975aa。Pages任务40041108007及Surge/Vercel任务40041108058均成功；Vercel生产部署状态READY。三个站点各24项资源全部HTTP 200，各站232个原文单元差异均为0。三站均实测主题切换及刷新保存、个人标记持久化、十个文化现场、五步故事、三组示意及地点导航，未发现控制台错误或手机横向溢出。旧Surge兼容入口也已核对为V4。

V3恢复发布页：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v3.0.0-20261021-preserved-20261024

V4固定版：https://github.com/07-Je-GT-Love-Personal-20260918/three-creeds-GTstudy/releases/tag/v4.0.0-20261024
