# 交给 Muse 领（free.overme.cn）

只收能直接交给 Muse 领的免费额度。标 ✅ 的已实测到账，标 ⏳ 的待实测、明说不装；🔴 强验证不收录；账号自带、无需领取动作的免费层也不收录（如 Cloudflare Workers AI，2026-12-16 实测确认无需领取后下架）。首页第二个 Tab「来源与发现工具」放线索来源与发现工具（只发现、不到账，不是MUSE代领清单）。

## 结构
- `build.py` — 生成器，数据在文件顶部 DEALS 列表，改完跑 `python3 build.py`
- `index.html` + `deals/<slug>/index.html` — 生成的静态页（部署的就是这些）
- `deals.json` / `llms.txt` / `deals/<slug>.md` — 给 Agent 的机器可读版（生成器自动输出）
- `sitemap.xml` / `robots.txt` / `data.json`
- 条件标签在 build.py 的 `CONDITIONS` 表（免绑卡/工作邮箱/实名/训练风险/周期），只写有依据的，未核实的 `no_card=None` 不标免绑卡；新条目同步补一行
- 统计走自托管 Umami（stats.overme.cn 的 free.overme.cn 站点），复制按钮发 `copy-prompt` / `copy-link` 事件

## 部署（Cloudflare Pages）
1. GitHub 建仓库（建议名 `free-overme`），把本目录推上去
2. Cloudflare 控制台 → Workers & Pages → Create → Pages → 连接该仓库
   - Build command 留空，Output directory 填 `/`（纯静态，无需构建）
3. 项目 Settings → Custom domains → 绑定 `free.overme.cn`（DNS 在 Cloudflare 会自动加记录）
4. 上线后到 Google Search Console 提交 sitemap：`https://free.overme.cn/sitemap.xml`

## 更新流程
1. 新线索从懒猫 AI / AIHot / 赛博鸡蛋 / 白嫖计找，官方页核实
2. 亲自实测代领一遍，记录等级、卡点、到账证据
3. 排序三段：✅已实测有效 → ⏳待实测有效 → 已过期（不论实测状态，排最后），组内按核实日期倒序（生成器自动排，不要手排）；首页有效期筛选默认「有效」，已过期条目首屏不展示，点「全部/已过期」才显示。改 build.py 的 DEALS（新条目必须标 `category`：`token`=Token/API 调用额度/积分，`other`=域名/应用内积分等非 API 权益）→ 跑生成器 → 推仓库，Pages 自动部署
4. 过期条目及时下架或标注

## 待办
- [x] Gladia / ScoutCode 实测（2026-12-17）
- [x] AssemblyAI 额度核实（2026-12-17，$50）
- [x] 复制按钮点击统计（2026-12-18 接入 Umami 事件）
- [ ] 待实测队列：Linkup（清 app.linkup.so Cookie 后用 hi@overme.cn 重测）/ 商汤 / 云知声（均需手机号）/ TokenRouter 免费调用验证；Bohrium 线索不实待定去留；String 已失效下架

