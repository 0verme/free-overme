#!/usr/bin/env python3
"""交给 Muse 领 — 静态站生成器。数据在 DEALS 里，改完跑 python3 build.py。"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
SITE = "https://free.overme.cn"
UPDATED = "2026-12-16"

# level: yellow=需本人配合一步 / pending=待实测
DEALS = [
 dict(slug="yunamo", name="Yunamo 免费终身域名", cat="免费域名",
      quota="终身免费二级域名", quota_note="每月 16 号发优惠码，当天用码终身 NL1000 抵到 0；loc.cc / gv.uy 可托管 Cloudflare",
      level="yellow", tested=True, verified=UPDATED,
      url="https://yunamo.com/",
      need="本人点 GitHub OAuth 授权，并选定要注册的名字",
      rules="先问我要注册的名字和备选名再动手。优惠码每月 16 号公布、只限当天（2026 年 12 月的码 FREEDEC2026 已过期，下月以官方公告为准，不要用过期码硬试）。期限默认 1 年，必须手动改「终身注册」再填优惠码，确认合计 NL0.00 再提交。19 个后缀可选，其中 loc.cc、gv.uy 支持托管到 Cloudflare。名字先到先得，热门短名在发码时很快被抢。",
      notes="实测到账（2026-12-16）：GitHub 登录后领 hjj.loc.cc，终身注册原价 NL1000，优惠码抵 −NL1000，实付 NL0、无绑卡，到期显示 2126 年。坑：发码当天站点后端曾严重故障十几分钟，查不了名字也进不了结算，恢复后热门名已被抢，备选名要提前想好。长期未解析的域名平台可邮件通知后释放，领完尽快指向可用站点；重要业务别全压在免费二级域名上。"),
 dict(slug="speechmatics", name="Speechmatics", cat="语音转写 API",
      quota="$100 免费额度", quota_note="注册赠金，12 个月有效，用完自动停、不扣费",
      level="yellow", tested=True, verified="2026-12-06",
      url="https://www.speechmatics.com/pricing",
      need="本人设密码 + 邮箱验证码",
      rules="密码至少 12 位，含大小写字母、数字、符号，且不能包含邮箱地址或邮箱用户名。姓/名非必填可留空。",
      notes="实测到账：控制台显示 100 credits available（1 credit = $1），Free 档，No card on file。免费档实时并发 2。不要开启 model-training discount（数据训练折扣），营销邮件不要勾。"),
 dict(slug="perch", name="Perch AI Starter", cat="大模型用量",
      quota="每月 $20 模型用量", quota_note="20,000 PT/月，月底重置，免信用卡",
      level="yellow", tested=True, verified="2026-12-06",
      url="https://www.perchai.app/pricing",
      need="本人点 Google/GitHub OAuth 授权（无邮箱注册）",
      rules="没有邮箱+密码注册，只有 Google / GitHub 一键登录。",
      notes="实测到账：0 / 20,000 PT，账单页写明免费、无需信用卡。坑：Starter Data Program 默认开启（去标识化数据用于训练），设置→隐私里找不到可操作开关，退出状态无法确认——敏感内容慎用。"),
 dict(slug="pixverse", name="PixVerse", cat="AI 视频生成",
      quota="初始 60 积分 + 每日 30 积分", quota_note="每日积分 UTC 0 点后首次登录发放，当天不用过期",
      level="yellow", tested=True, verified="2026-12-06",
      url="https://pixverse.ai/",
      need="本人设密码 + 邮箱验证码",
      rules="密码 8-20 个字符，必须含字母、数字和符号，符号只能用 !@#$%^&*+=_-，不能有句点、问号、空格。建议设 12-16 位。",
      notes="实测纠正：很多聚合站写“每日 60 积分”是错的，那是付费档；免费基础版是初始 60 + 每日 30。免费生成带水印、最高 720P、并发 2。"),
 dict(slug="assemblyai", name="AssemblyAI", cat="语音转写 API",
      quota="免费层（额度待核实）", quota_note="线索称 185 小时转写，尚未实测确认",
      level="yellow", tested=False, verified="2026-12-06",
      url="https://www.assemblyai.com/pricing",
      need="本人点邮箱里的魔法登录链接",
      rules="无密码、无验证码，注册后邮件发魔法链接，1 小时有效。链接要在准备长期使用的那个浏览器里点开，登录态落在哪个浏览器就在哪个浏览器用。",
      notes="账号已实测建好，但免费额度数字尚未核实，核实前请以官网为准。"),
 dict(slug="gladia", name="Gladia", cat="语音转写 API",
      quota="€50 免费额度", quota_note="新账号赠金，待实测",
      level="pending", tested=False, verified="2026-12-06",
      url="https://www.gladia.io/pricing",
      need="预计：本人设密码 + 邮箱验证码",
      rules="先看页面密码规则再设密码。",
      notes="待实测：额度与绑卡要求以实测后更新为准。"),
 dict(slug="scoutcode", name="ScoutCode", cat="AI 编程",
      quota="免费 200/400 请求/天", quota_note="待实测",
      level="pending", tested=False, verified="2026-12-06",
      url="https://scoutcode.ai/",
      need="预计：邮箱注册",
      rules="先看页面密码规则再设密码。",
      notes="待实测。"),
 dict(slug="cloudflare-workers-ai", name="Cloudflare Workers AI", cat="大模型 API",
      quota="每天 10,000 Neurons 免费", quota_note="待实测",
      level="pending", tested=False, verified="2026-12-06",
      url="https://developers.cloudflare.com/workers-ai/",
      need="预计：Cloudflare 账号登录授权",
      rules="已有 Cloudflare 账号的直接授权即可。",
      notes="待实测。"),
]

def prompt(d):
    return (f"帮我领 {d['name']} 的免费额度（{d['quota']}），官方入口：{d['url']} 。\n"
            f"要求：用我自己设备的浏览器操作；费用上限 0，只开免费档，不绑卡、不订阅、不购买；"
            f"注册邮箱用我的常用邮箱。{d['rules']}"
            f"遇到设密码、邮箱验证码、扫码、OAuth 授权、绑卡、实名就停下来等我本人处理，不要替我决定。"
            f"不要勾营销邮件，不要开启数据训练类可选授权，不要多开账号。"
            f"领完核实额度是否到账（金额、有效期、限制），截图或把页面原文告诉我；不要创建或展示 API Key 明文。")

CSS = """
:root{--bg:#faf9f7;--card:#fff;--ink:#1a1a18;--mut:#6b6b66;--line:#e7e4de;--acc:#b45309;--yel:#fef3c7;--yelink:#92400e;--gry:#f0efec}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;background:var(--bg);color:var(--ink);line-height:1.65}
.wrap{max-width:880px;margin:0 auto;padding:24px 16px 64px}
header{padding:40px 0 8px}h1{font-size:34px;margin:0 0 8px}.sub{color:var(--mut);font-size:16px;max-width:640px}
.badge{display:inline-block;padding:2px 10px;border-radius:999px;font-size:13px;font-weight:600}
.b-yellow{background:var(--yel);color:var(--yelink)}.b-pending{background:var(--gry);color:var(--mut)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:14px;margin-top:24px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;text-decoration:none;color:inherit;display:block}
.card:hover{border-color:var(--acc)}.card h3{margin:6px 0 4px;font-size:19px}.cat{color:var(--mut);font-size:13px}
.quota{font-size:17px;font-weight:700;color:var(--acc);margin:8px 0 2px}.note{color:var(--mut);font-size:14px}
.meta{font-size:13px;color:var(--mut);margin-top:10px}
pre{background:#1a1a18;color:#f5f2ea;padding:16px;border-radius:12px;white-space:pre-wrap;word-break:break-word;font-size:14px;line-height:1.7}
button{background:var(--acc);color:#fff;border:0;padding:10px 22px;border-radius:10px;font-size:15px;cursor:pointer;font-weight:600}
.btn2{display:inline-block;margin-left:10px;color:var(--acc);text-decoration:none;font-weight:600}
section{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px;margin-top:18px}
h2{font-size:20px;margin:0 0 10px}footer{color:var(--mut);font-size:13px;margin-top:40px}
a{color:var(--acc)}
"""

def page(title, desc, body, path):
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}"><style>{CSS}</style></head>
<body><div class="wrap">{body}
<footer>交给 Muse 领 · 每条额度都亲自实测过才上架，数字以核实日期为准，厂商规则随时会变，领之前以官方页为准。<br>
线索来源：懒猫 AI、AIHot、赛博鸡蛋、白嫖计（CC BY 4.0）及厂商官方页；卡片内容为本站实测后自写。</footer>
</div></body></html>"""

def badge(d):
    if d["level"] == "yellow":
        return '<span class="badge b-yellow">🟡 Muse 领到最后一步</span>'
    return '<span class="badge b-pending">⏳ 待实测</span>'

cards = "".join(f"""
<a class="card" href="/deals/{d['slug']}/">{badge(d)}
<h3>{html.escape(d['name'])}</h3><div class="cat">{html.escape(d['cat'])}</div>
<div class="quota">{html.escape(d['quota'])}</div><div class="note">{html.escape(d['quota_note'])}</div>
<div class="meta">{'✅ 已实测 · ' if d['tested'] else ''}核实于 {d['verified']}</div></a>""" for d in DEALS)

index_body = f"""
<header><h1>交给 Muse 领</h1>
<p class="sub">只收能直接交给 Muse 领的免费额度。每条都亲自实测过：复制一句话发给你的 Muse，
它领到最后一步，你只需设个密码、填个验证码或点一下授权。需要实名、绑卡、学生认证的一律不收录。</p></header>
<div class="grid">{cards}</div>
<section><h2>怎么用</h2>
<p>1. 挑一条，打开详情页，复制提示词。<br>
2. 发给你的 Muse（建议在你自己电脑的浏览器里跑，账号登录态留在你设备上）。<br>
3. 它停下来等你时，你处理那一步：设密码、验证码或授权点击。<br>
4. 领完让它核实余额截图给你。</p>
<p>还没有 Muse？新用户加入后 48 小时内在设置里兑换邀请码，双方都有额度奖励，具体以邀请页显示为准。</p></section>
<section><h2>选品标准</h2>
<p>🟡 Muse 能走完大半、只差本人一步的，收录并标明卡点；🔴 必须实名/绑卡/手机号强验证的，不收录
（例如 AMD Radeon Token Factory 注册必须 +86 手机号短信，实测后已剔除）。
聚合站的数字经常抄错——本站数字以实测到账为准。</p></section>
"""
(ROOT / "index.html").write_text(page("交给 Muse 领｜能让 Muse 帮你领的免费额度",
    "只收能直接交给 Muse 领的 AI 免费额度，每条亲自实测，复制一句话让 Muse 帮你领。", index_body, "/"), encoding="utf-8")

for d in DEALS:
    p = prompt(d)
    body = f"""
<p><a href="/">← 全部额度</a></p>
<header>{badge(d)}<h1>{html.escape(d['name'])} 免费额度：复制这句话让 Muse 帮你领</h1>
<p class="sub">{html.escape(d['cat'])} · 核实于 {d['verified']}{' · ✅ 已实测到账' if d['tested'] else ' · ⏳ 待实测'}</p></header>
<section><h2>额度</h2><div class="quota">{html.escape(d['quota'])}</div>
<p>{html.escape(d['quota_note'])}</p>
<p>你需要配合的一步：<b>{html.escape(d['need'])}</b></p>
<p>官方入口：<a href="{d['url']}" rel="nofollow noopener" target="_blank">{d['url']}</a></p></section>
<section><h2>复制给 Muse</h2><pre id="prompt">{html.escape(p)}</pre>
<button onclick="navigator.clipboard.writeText(document.getElementById('prompt').innerText).then(()=>this.textContent='已复制 ✓')">复制提示词</button>
<a class="btn2" href="{d['url']}" rel="nofollow noopener" target="_blank">打开官方入口 →</a></section>
<section><h2>实测记录与坑</h2><p>{html.escape(d['notes'])}</p><p>{html.escape(d['rules'])}</p></section>
"""
    out = ROOT / "deals" / d["slug"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page(f"{d['name']} 免费额度｜交给 Muse 领",
        f"{d['name']} {d['quota']}，复制提示词让 Muse 帮你领。{d['quota_note']}。",
        body, f"/deals/{d['slug']}/"), encoding="utf-8")

urls = ["/"] + [f"/deals/{d['slug']}/" for d in DEALS]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(ROOT / "data.json").write_text(json.dumps(DEALS, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"built {len(DEALS)} deals + index")
