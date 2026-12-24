"""Build the bilingual, source-linked engineering case studies. No dependencies."""
import argparse
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRIVING = "https://github.com/LUOaini1213/driving-3dgs/blob/584da6dd12db4eb81dbe8819887de62725c10bec/"
MFG = "https://github.com/LUOaini1213/manufacturing-planning-agent/"
MFG_SOURCE = MFG + "blob/b00721143d88b61f98894f853626fee0ba572676/"
IFC = "https://github.com/LUOaini1213/ifcsg-precheck/"
IFC_SOURCE = IFC + "blob/fd48ad5664be8903442a1b70db917a7059830999/"


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


CASES = {
    "manufacturing": {
        "tag": "01 · DECISION WORKFLOW",
        "en": {
            "title": "Replan the future. Keep the work already done.",
            "deck": "After a machine outage, a solver proposes a new schedule and a simulation compares it with the original from the same moment. Nothing moves forward until the operator confirms, and finished work stays untouched.",
            "name": "Manufacturing planning",
            "problem": "At hour 2, a machine fails while a job is partly fabricated. Replacing the entire schedule would erase completed work and could move an operation that has already started. A useful planner must preserve both commitments before improving the remaining horizon.",
            "decisions": [
                ("One state, two futures", "From the same state at the moment of failure, a simulation (SimPy) runs both the original schedule and the candidate from the optimiser (HiGHS). Completed operations stay frozen; work in progress keeps its machine and remaining duration."),
                ("A proposal is not a dispatch", "Compare completion, unfinished units, overtime and the timeline before confirming. Each proposal can be confirmed once; the second outage is then compared from the resulting state."),
                ("Failure keeps an explainable path", "The solver runs in an isolated process. A failed or timed-out solve publishes no proposal and does not advance execution. Infeasible or worse candidates keep the original recommendation; stale confirmations cannot apply a proposal to a different snapshot."),
            ],
            "demo": "The public page replays a recorded, authored scenario. To edit an outage and run the actual solver, start the local demo after installing the repository requirements:",
            "command": "python -m mpa.demo --port 8840",
            "steps": ["Compare the default M1 outage from hour 2 to 6.", "Look at the work already done, which no longer changes, and the work remaining; confirm a choice and advance to hour 3.5.", "Compare the second outage, this time on M2, advance again and download the full record."],
            "boundary": "This is a four-unit synthetic exercise on a bounded time grid. It tests the replanning and comparison logic, not factory throughput gains or LLM planning quality. There is no connection to shop-floor equipment.",
            "evidence": [(MFG_SOURCE + "docs/BROWSER_DEMO.md", "Setup, replay and limits"), (MFG_SOURCE + "mpa/demo.py", "Session, proposal and confirmed-transition implementation"), (MFG_SOURCE + "mpa/demo_worker.py", "Isolated solver worker"), (MFG + "actions/runs/38220624031", "Exact-source solver, simulation and workflow checks")],
            "demo_label": "Open the recorded replay", "demo_url": "https://luoaini1213.github.io/manufacturing-planning-agent/",
            "strip": [("Observe", "snapshot + outage"), ("Compare", "original / candidate"), ("Confirm", "explicit choice"), ("Continue", "from the new state")],
        },
        "zh": {
            "title": "重排未来，保留已经发生的工作。",
            "deck": "设备故障后，求解器给出新排程，仿真把它和原排程从同一时刻起分别跑完再对比；操作员确认后才往下执行，已经完成的工作不会改动。",
            "name": "制造滚动规划",
            "problem": "第 2 小时，设备发生故障，一件任务已经加工了一部分。整份排程直接重写，会抹掉已完成的工作，还可能把已开工任务移到另一台设备。能用的重排要先保住这两部分，再优化剩余时段。",
            "decisions": [
                ("同一状态，两条未来", "从故障时刻的同一份状态出发，用仿真（SimPy）分别跑完原排程和优化求解器（HiGHS）给出的候选排程。已完成工序不再改动；在制品保留原设备与剩余加工时间。"),
                ("提案经过确认才推进", "先比较完工、未完成、加班与时间线，再明确确认。每个方案只能确认一次；第二次故障从推进后的新状态重新比较。"),
                ("失败仍有可解释的路径", "求解器在隔离进程中运行；失败或超时不会发布提案，也不会推进执行。候选不可行或更差时，仍推荐原排程；过期的确认不能把提案用到另一份快照上。"),
            ],
            "demo": "公开页面播放一个自编场景的录制结果。要修改故障并调用实际求解器，请安装仓库依赖后启动本地演练：",
            "command": "python -m mpa.demo --port 8840",
            "steps": ["比较默认 M1 在第 2 至 6 小时停机的结果。", "查看已经执行、不再改动的部分和剩余工作，确认选择并推进到第 3.5 小时。", "比较第二次故障（M2 停机），再次推进并下载完整记录。"],
            "boundary": "这是四件任务、有限时间网格上的合成演练。它检验的是重排和比较的逻辑，不代表工厂产能提升或 LLM 排程能力。演练没有连接生产设备。",
            "evidence": [(MFG_SOURCE + "docs/BROWSER_DEMO.md", "安装、回放与局限"), (MFG_SOURCE + "mpa/demo.py", "会话、提案与确认推进实现"), (MFG_SOURCE + "mpa/demo_worker.py", "隔离求解进程"), (MFG + "actions/runs/38220624031", "对应源码的求解、仿真与工作流检查")],
            "demo_label": "打开录制回放", "demo_url": "https://luoaini1213.github.io/manufacturing-planning-agent/",
            "strip": [("观察", "快照 + 故障"), ("比较", "原排程 / 候选"), ("确认", "明确选择"), ("继续", "从新状态往下执行")],
        },
    },
    "ifc-review": {
        "tag": "02 · TYPED ENGINEERING DATA",
        "en": {
            "title": "A reported number needs a type and a unit.",
            "deck": "A self-check for BIM models (IFC files) before they go to CORENET X, Singapore's building-approval platform: property findings trace back to the original value and unit, gaps are filled only where the model supports it, and the rest is left to a designer.",
            "name": "IFC review and enrichment",
            "problem": "The same numeric value can mean millimetres, metres or a dimensionless ratio. Treating every property name as a measurement produces plausible-looking but incorrect checks. A useful report must show what was read and why a conversion or derivation was allowed.",
            "decisions": [
                ("Read the IFC semantics", "Keep the original value, IFC measure type and explicit or project unit. A generic IfcReal with no explicit physical unit does not acquire a length dimension because of its property name. Unknown units remain unresolved."),
                ("Fill only with justified evidence", "Geometry-derived values are written as typed measures with units. Existing nonempty values are preserved, and shared property sets are separated before changing one element."),
                ("Make review navigable", "Filter findings by agency, severity, element identity, property and status. Inspect all findings, export the filtered view, and retain the complete report and derivation evidence."),
            ],
            "demo": "Open the authored three-slab example, compare the before/after reports, inspect a conversion and a deferred field, then download the findings. Rebuild it locally with:",
            "command": "python scripts/report_demo.py --output-dir demos/report-review",
            "steps": ["Start with the original report and locate a specific GlobalId or property.", "Compare the report after filling: the values written, their sources and the items still unresolved.", "Download Hashes and verification (a JSON file): its independent_reopen part is the check by a separate script that reopens the IFC files. Export the filtered findings; the totals stay unchanged."],
            "boundary": "This static report replay uses a small self-authored IFC and illustrative rules; it processes no visitor files. It is not an official regulatory rulebook or an approval decision. Geometry assumptions, absent values and unknown units remain visible for human review.",
            "evidence": [(IFC + "blob/7a3455576b566a198d9729f9dfb4420cac8de7d2/docs/REPORT_REVIEW.md", "Workflow, reproduction and limits"), (IFC_SOURCE + "src/ifcsg_precheck/report.py", "Report implementation"), (IFC_SOURCE + "scripts/verify_report_demo.py", "Script that reopens the IFC files and checks the written values"), ("https://github.com/LUOaini1213/ifcsg-precheck/actions/runs/38215169532", "Exact-source checks and mutation verification")],
            "demo_label": "Open the report workflow", "demo_url": "https://luoaini1213.github.io/ifcsg-precheck/",
            "strip": [("Read", "value / type / unit"), ("Check", "after unit conversion"), ("Fill", "write and log source / defer"), ("Verify", "reopen the file and check")],
        },
        "zh": {
            "title": "报告里的数字，需要类型与单位。",
            "deck": "BIM 模型（IFC 文件）提交新加坡建筑报批平台 CORENET X 之前的自查：属性检查的结论都能追到原始数值和单位；有依据的缺项自动补上，其余留给设计人员。",
            "name": "IFC 检查与补全",
            "problem": "同一个数值可能表示毫米、米，或无量纲比值。仅靠属性名猜测尺寸，会生成看似合理却错误的检查。可用的报告必须说明读取了什么，以及为什么允许换算或推导。",
            "decisions": [
                ("读取 IFC 语义", "保留原始值、IFC 度量类型与显式或项目单位。未声明物理单位的通用 IfcReal 数值，不会因为属性名像长度就被当成长度；单位不明的标为未核实。"),
                ("依据足够才补全", "由几何算出的尺寸，连同 IFC 度量类型和单位一起写入。已有的非空值不动；几个构件共用的属性集先拆开，再改其中一个。"),
                ("让审阅可以定位", "按机构、严重度、构件标识、属性与状态筛选，查看全部问题，导出当前筛选，同时保留完整报告与推导依据。"),
            ],
            "demo": "打开自编的三个楼板示例，对照补全前后，查看单位转换与暂缓项，再下载检查结果。本地重建命令：",
            "command": "python scripts/report_demo.py --output-dir demos/report-review",
            "steps": ["从原始报告按 GlobalId 或属性定位一项检查。", "对照补全后的报告，查看写入的数值及其来源，以及仍未解决的项。", "下载 Hashes and verification（JSON 文件），其中 independent_reopen 一段是另一个脚本重新打开 IFC 文件做的核对；导出筛选结果，总数不随筛选变化。"],
            "boundary": "静态报告回放使用小型自编 IFC 与示意规则，不处理访客文件，也不是正式监管规则库或审批结论。几何假设、缺失值与未知单位会保留，交给人工复核。",
            "evidence": [(IFC + "blob/7a3455576b566a198d9729f9dfb4420cac8de7d2/docs/REPORT_REVIEW.md", "流程、复现方法与边界"), (IFC_SOURCE + "src/ifcsg_precheck/report.py", "报告实现"), (IFC_SOURCE + "scripts/verify_report_demo.py", "重新打开 IFC 文件核对写入值的脚本"), ("https://github.com/LUOaini1213/ifcsg-precheck/actions/runs/38215169532", "对应源码的检查与变异验证")],
            "demo_label": "打开报告流程", "demo_url": "https://luoaini1213.github.io/ifcsg-precheck/",
            "strip": [("读取", "数值 / 类型 / 单位"), ("检查", "统一单位后比较"), ("补全", "写入并记来源 / 暂缓"), ("复核", "重新打开文件核对")],
        },
    },
    "driving": {
        "tag": "03 · RESEARCH TO BROWSER",
        "en": {
            "title": "From a reconstruction experiment to an inspectable scene.",
            "deck": "A street rebuilt from about eight seconds of front-camera video and laser scans with 3D Gaussian Splatting (3DGS). Move around it in the browser; image quality was scored offline on frames kept out of training.",
            "name": "Driving-scene 3DGS",
            "problem": "A research export is only useful to a visitor if it loads reliably and its limits remain clear. This case uses one eight-second clip from Argoverse 2, a public self-driving dataset, and adds a lightweight public viewer to the archived experiments.",
            "decisions": [
                ("Keep evaluation provenance visible", "Every eighth frame is held out, and image quality is compared with simply copying the nearest training frame. The first runs (the scene shown here is one of them) were initialised from all laser scans, including those used in the depth test, so their depth scores serve only as a contrast. Later runs leave the test scans out, and their depth error is compared with a laser-only baseline."),
                ("Check the whole file before rendering", "With HTTP compression, the length in the response header is the compressed size, which is smaller than the scene itself. So the viewer downloads the whole file, checks its decompressed size and only then hands it to the renderer. Returning to the preview closes the renderer."),
                ("Let visitors choose the resource cost", "A still screenshot loads first. The scene and renderer load only after Explore in 3D. Download and preparation have distinct states; once the scene is ready, users can move, reset and return to the preview."),
            ],
            "demo": "The public page contains an actual interactive 3D scene. Open the viewer, choose Explore in 3D, drag the scene, reset the view, return to the preview and load it again.",
            "command": None,
            "steps": ["From the preview screenshot, load the scene file: 309,957 Gaussians, about 9.9 MB.", "Move the camera, reset it and release the renderer by returning to preview.", "Read the source inventory and archived measurements alongside the rendering limits."],
            "boundary": "Single clip, single front camera, static scene representation: moving objects, blur, gaps and off-path floaters remain. On 20 held-out frames the 309,957 published Gaussians score 26.56 dB PSNR, against 20.71 dB for copying the nearest training frame; on LPIPS, a perceptual metric, copying still beats the unpruned model. That PSNR was measured offline, before the export packed colours and rotations into bytes; it is not the image quality in the browser. Small-screen layout checks do not establish physical-phone performance. Data © 2021 Argo AI, LLC; AV2 derivatives are CC BY-NC-SA 4.0 for non-commercial technical demonstration.",
            "evidence": [(DRIVING + "docs/PUBLIC_VIEWER.md", "Viewer and publishing notes"), (DRIVING + "README.md", "Archived experiment, baselines and limitations"), (DRIVING + "site/scene-promise.js", "Code that checks the downloaded scene file"), ("https://luoaini1213.github.io/driving-3dgs/source-index.json", "Published asset hash inventory")],
            "demo_label": "Explore the 3D scene", "demo_url": "https://luoaini1213.github.io/driving-3dgs/",
            "strip": [("Experiment", "held-out evidence"), ("Package", "fixed scene + hashes"), ("Explore", "move / reset"), ("Release", "return to preview")],
        },
        "zh": {
            "title": "从重建实验，走到可检查的三维场景。",
            "deck": "用约 8 秒的车载前视视频和激光扫描重建一段街道（3D Gaussian Splatting，简称 3DGS），可以在浏览器里移动视角查看；画质用没参与训练的帧离线评测。",
            "name": "驾驶场景 3DGS",
            "problem": "训练好的场景要能在浏览器里稳定打开，也要讲清局限，别人才能判断它有没有用。这里用的是自动驾驶公开数据集 Argoverse 2 里的一段八秒视频，实验记录之外另做了一个轻量查看器。",
            "decisions": [
                ("让评测来源可见", "每 8 帧留出 1 帧不参与训练，画质和“直接复制最近一帧”比较。最早几次训练（包括这里展示的场景）初始化时用了全部激光扫描，其中有评测用的，所以深度成绩只作对照；后来的训练去掉了评测扫描，深度误差再和只用激光的基线比较。"),
                ("先核对完整文件，再开始渲染", "服务器压缩传输时，响应头里的长度是压缩后的大小，比场景本身小。所以查看器先下载完整文件，核对解压后的字节数，再交给渲染器；返回预览会关掉整个渲染器。"),
                ("由访客选择资源开销", "先显示一张预览截图，点击 Explore in 3D 后才加载场景和渲染器。下载与准备有独立状态；准备完成后可以移动、复位并返回预览。"),
            ],
            "demo": "公开页面提供实际可交互的三维场景。打开查看器，点击 Explore in 3D，拖动场景、恢复视角、返回预览，再次加载。",
            "command": None,
            "steps": ["从预览截图开始，加载含 309,957 个高斯的场景文件（约 9.9 MB）。", "移动相机、恢复视角，再通过返回预览释放渲染器。", "结合源码清单、历史评测与渲染局限判断结果。"],
            "boundary": "单段视频、单个前视相机、静态场景表示：动态物体、模糊、空洞和偏离轨迹的漂浮物仍存在。公开的 309,957 个高斯在 20 个留出帧上 PSNR 为 26.56 dB，直接复制最近一帧为 20.71 dB；但按感知指标 LPIPS，直接复制仍好过未删减的模型。这个 PSNR 是离线、在颜色和旋转压成字节之前测的，不是浏览器里的画质。小屏布局检查不代表实体手机性能。Data © 2021 Argo AI, LLC；AV2 衍生物按 CC BY-NC-SA 4.0 提供，仅作非商业技术展示。",
            "evidence": [(DRIVING + "docs/PUBLIC_VIEWER.md", "查看器与发布说明"), (DRIVING + "README.md", "历史实验、基线与局限"), (DRIVING + "site/scene-promise.js", "核对下载文件的代码"), ("https://luoaini1213.github.io/driving-3dgs/source-index.json", "已发布资产哈希清单")],
            "demo_label": "探索三维场景", "demo_url": "https://luoaini1213.github.io/driving-3dgs/",
            "strip": [("实验", "留出帧依据"), ("打包", "固定资产 + 哈希"), ("探索", "移动 / 复位"), ("释放", "返回预览")],
        },
    },
}

FACTS = {
    'manufacturing': {
        'en': [('2/4 → 4/4', 'Units finished after the first outage: original → new schedule (made-up example)'), ('2 outages', 'In the recorded exercise; a plan is confirmed before time advances'), ('0 model calls', 'HiGHS and SimPy compute this example')],
        'zh': [('2/4 → 4/4', '第一次停机后的完工件数：原排程 → 新排程（自编算例）'), ('2 次停机', '录制演练中依次发生，每次确认方案后才推进'), ('0 次模型调用', '本例由 HiGHS 与 SimPy 计算')],
    },
    'ifc-review': {
        'en': [('250 mm → 0.25 m', 'Converted for the check; the original 250 mm stays in the model'), ('9 writes', 'Values filled in the sample model, each with its source'), ('1 deferred', 'Unknown unit kept for review')],
        'zh': [('250 mm → 0.25 m', '统一单位后用于检查；模型里的 250 mm 不改'), ('9 次写入', '自编示例中可追溯的补全'), ('1 项暂缓', '未知单位保留待复核')],
    },
    'driving': {
        'en': [('1 clip · ~8 s', 'Single front camera · Argoverse 2'), ('309,957', 'Gaussians (small 3D ellipsoids) in the published scene'), ('9,918,624 bytes', 'Scene file after decompression')],
        'zh': [('1 段 · 约 8 秒', '单前视相机 · Argoverse 2'), ('309,957', '公开场景里的三维高斯椭球数'), ('9,918,624 字节', '场景文件解压后的大小')],
    },
}


def filename(slug, lang):
    return slug + ("-zh" if lang == "zh" else "") + ".html"


def shell(title, description, lang, paired, filename_, body):
    zh = lang == "zh"
    home = "../index.html" if zh else "../en.html"
    hub = "index.html" if zh else "en.html"
    return f'''<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | Wenjie Luo</title><meta name="description" content="{escape(description, quote=True)}">
<link rel="canonical" href="https://luoaini1213.github.io/cases/{filename_}">
<link rel="alternate" hreflang="{'en' if zh else 'zh-CN'}" href="https://luoaini1213.github.io/cases/{paired}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../style.css"><link rel="stylesheet" href="case.css?v=20261012">
<script src="case.js" defer></script>
</head>
<body class="case-page">
<a class="skip-link" href="#content">{'跳到主要内容' if zh else 'Skip to content'}</a>
<nav class="case-nav" aria-label="{'主导航' if zh else 'Main navigation'}"><div>
<a class="case-logo" href="{home}"><span class="logo-mark" aria-hidden="true"></span>Wenjie Luo</a>
<span class="case-nav-links"><a href="{hub}">{'工程案例' if zh else 'Engineering cases'}</a><a href="../resumes/">{'按方向看' if zh else 'By field'}</a><a class="case-language" href="{paired}" hreflang="{'en' if zh else 'zh-CN'}">{'EN' if zh else '中文'}</a>
<button class="case-theme" type="button" aria-label="{'切换主题' if zh else 'Switch theme'}" aria-pressed="false">{'主题' if zh else 'Theme'} <span aria-hidden="true">◐</span></button></span>
</div></nav>
<main id="content" class="case-main">{body}</main>
<footer class="case-footer"><span>Wenjie Luo · {'个人工程项目' if zh else 'Personal engineering projects'}</span><a href="{home}#contact">{'联系我' if zh else 'Contact'}</a><span>{'案例更新' if zh else 'Case update'} · 2026-12</span></footer>
</body></html>
'''


def case_page(slug, lang):
    d = CASES[slug][lang]
    zh = lang == "zh"
    headings = ["问题", "实现决策", "亲自检查", "适用边界", "来源与验证"] if zh else ["The problem", "Implementation decisions", "Inspect it yourself", "Scope and limits", "Sources and verification"]
    strip = ''.join(f'<li><b>{escape(a)}</b><span>{escape(b)}</span></li>' for a, b in d['strip'])
    decisions = ''.join(f'<article class="decision"><span class="decision-number">0{i}</span><div><h3>{escape(a)}</h3><p>{escape(b)}</p></div></article>' for i, (a, b) in enumerate(d['decisions'], 1))
    steps = ''.join(f'<li>{escape(s)}</li>' for s in d['steps'])
    evidence = ''.join(f'<li>{link(u, label)}<span aria-hidden="true"> ↗</span></li>' for u, label in d['evidence'])
    facts = ''.join(f'<div><strong>{escape(value)}</strong><span>{escape(label)}</span></div>' for value, label in FACTS[slug][lang])
    command = f'<pre><code>{escape(d["command"])}</code></pre>' if d['command'] else ''
    picture = '''<figure class="scene-preview"><img src="https://luoaini1213.github.io/driving-3dgs/assets/preview.jpg" width="960" height="540" loading="lazy" alt="Recorded 3DGS scene preview from the archived driving reconstruction"><figcaption>''' + ('预览截图' if zh else 'Preview screenshot') + ''' · Data © 2021 Argo AI, LLC · <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a> · <a href="https://luoaini1213.github.io/driving-3dgs/NOTICES.txt">Asset attribution</a></figcaption></figure>''' if slug == 'driving' else ''
    body = f'''<header class="case-hero"><p class="case-kicker">{CASES[slug]['tag']}</p><h1>{escape(d['title'])}</h1><p class="case-deck">{escape(d['deck'])}</p><div class="case-actions">{link(d['demo_url'], d['demo_label'])}{link('#evidence', '查看源码依据' if zh else 'Read the evidence')}</div></header>
<ol class="flow-strip" aria-label="{'处理流程' if zh else 'Workflow'}">{strip}</ol>
<div class="case-facts" aria-label="{'示例范围与记录' if zh else 'Example scope and recorded evidence'}">{facts}</div>
{picture}
<div class="case-layout"><aside class="case-toc" aria-label="{'本页导航' if zh else 'On this page'}">{''.join(link('#'+key,label) for key,label in zip(['problem','decisions','demo','limits','evidence'],headings))}</aside><div>
<section id="problem" class="case-section"><h2>{headings[0]}</h2><p>{escape(d['problem'])}</p></section>
<section id="decisions" class="case-section"><h2>{headings[1]}</h2>{decisions}</section>
<section id="demo" class="case-section"><h2>{headings[2]}</h2><p>{escape(d['demo'])}</p>{command}<ol class="inspection-steps">{steps}</ol><p>{link(d['demo_url'], d['demo_label']+' →')}</p></section>
<section id="limits" class="case-section case-limits"><h2>{headings[3]}</h2><p>{escape(d['boundary'])}</p></section>
<section id="evidence" class="case-section"><h2>{headings[4]}</h2><ul class="evidence-links">{evidence}</ul><p class="source-note">{'源码和 CI 链接用于检查实现与复现状态；测试通过不等于部署成功或实际业务收益。' if zh else 'Source and CI links let you inspect the implementation and reproducibility. Passing checks do not establish deployment success or business gains.'}</p></section>
</div></div>
<nav class="next-cases" aria-label="{'其他案例' if zh else 'Other cases'}">{''.join(link(filename(key,lang), CASES[key][lang]['name']+' →') for key in CASES if key!=slug)}</nav>'''
    return shell(d['name'], d['deck'], lang, filename(slug, 'en' if zh else 'zh'), filename(slug, lang), body)


def hub_page(lang):
    zh = lang == 'zh'
    title = '可操作、可复核的工程案例。' if zh else 'Engineering work you can inspect.'
    deck = '三个个人项目：机器故障后重排生产、检查 BIM 模型的属性和单位、在浏览器里看重建的街道。每个都有演示、源码和局限说明。' if zh else 'Three personal projects: rescheduling production after a machine fails, checking properties and units in a BIM model, and viewing a reconstructed street in the browser. Each has a demo, its source and its limits.'
    labels = [('状态与决策', 'State and decisions'), ('数据与复核', 'Data and verification'), ('研究与交付', 'Research and delivery')]
    rows = ''
    for i, (slug, d) in enumerate(CASES.items()):
        text = d[lang]
        process = ' → '.join(a for a, _ in text['strip'])
        rows += f'''<article class="case-row"><div class="case-row-label"><span>0{i+1}</span><p>{labels[i][0 if zh else 1]}</p></div><div><h2>{link(filename(slug,lang), text['name'])}</h2><p>{escape(text['deck'])}</p><p class="row-flow">{escape(process)}</p><a class="row-open" href="{filename(slug,lang)}">{'阅读案例' if zh else 'Read the case'} <span aria-hidden="true">↗</span></a></div></article>'''
    body = f'''<header class="case-hero hub-hero"><p class="case-kicker">SELECTED ENGINEERING CASES</p><h1>{title}</h1><p class="case-deck">{deck}</p></header><div class="case-rows">{rows}</div><section class="hub-note"><h2>{'从演示走到依据' if zh else 'From demonstration to evidence'}</h2><p>{'制造公开页是录制回放，本地演练才调用实际求解器；IFC 公开页使用自编示例；3DGS 页面加载实际场景。每个案例都写明输入、验证方式和局限。' if zh else 'Manufacturing offers a recorded public replay and an actual local solver. IFC uses an authored example. The 3DGS viewer loads the actual scene. Each case explains its inputs, verification and limits.'}</p><a href="../resumes/">{'按方向看项目' if zh else 'See projects by field'} →</a></section>'''
    name, paired = ('index.html', 'en.html') if zh else ('en.html', 'index.html')
    return shell('工程案例' if zh else 'Engineering cases', deck, lang, paired, name, body)


def build(check=False):
    outputs = {'index.html': hub_page('zh'), 'en.html': hub_page('en')}
    outputs.update({filename(slug, lang): case_page(slug, lang) for slug in CASES for lang in ('en', 'zh')})
    folder = ROOT / 'cases'
    folder.mkdir(exist_ok=True)
    for name, content in outputs.items():
        target = folder / name
        if check:
            if not target.exists() or target.read_text(encoding='utf-8') != content:
                raise SystemExit(f'Generated case differs: {name}; run python scripts/build_cases.py')
        else:
            target.write_text(content, encoding='utf-8', newline='\n')
    print(f'{"Verified" if check else "Built"} {len(outputs)} bilingual case pages')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    build(parser.parse_args().check)
