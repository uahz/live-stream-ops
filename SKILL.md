---
name: live-stream-ops
description: 面向抖音/视频号/快手/淘宝直播主播与运营的直播全流程工具集。覆盖开播前脚本与排品、开播中场控与逼单话术、下播后回放拆解与切片挖掘。当用户需要生成直播脚本、拆解直播回放提取爆款话术、生成排品表、憋单/逼单话术、直播切片标记、场控SOP、直播复盘时使用。触发词：直播脚本、直播话术、直播复盘、直播回放拆解、排品表、憋单、逼单、返场、直播切片、场控、直播SOP、直播运营、直播带货、live script、live ops。
agent_created: true
---

# 直播运营工具集

## Overview

把"开播前-开播中-下播后"的直播运营工作流结构化产出。面向带货直播与内容直播两类场景，输出可直接照着用的脚本、排品表、话术、切片清单和复盘报告，而非泛泛建议。覆盖抖音、视频号、快手、淘宝直播。

## 核心能力

### 1. 直播脚本生成
输入赛道、商品、直播时长、受众，输出分时段脚本：暖场→引流款→主推爆款→福利款→利润款→返场→收尾，每段含话术、动作、节奏标签与时长。结构与话术模板见 `references/script-structure.md`。

### 2. 直播回放拆解
输入直播回放（视频文件或转写文本+时间轴），拆成结构分段，标记高互动节点、憋单节点、高停留节点，做爆款归因与六维评分，输出可借鉴策略。方法论见 `references/replay-decomposition.md`。

### 3. 排品表生成
输入商品清单与目标GMV，输出款型分类（引流款/利润款/爆款/福利款/话题款）、排品顺序、每品时长、讲解要点与价格节奏。规则见 `references/product-lineup.md`；调用 `scripts/generate_lineup.py` 可自动产出 CSV 排品表。

### 4. 憋单逼单话术
按场景（聚人气/憋价/铺垫/逼单/返场/救场）生成话术模板，适配不同品类与价格带。话术库见 `references/conversion-scripts.md`。

### 5. 直播切片挖掘
标记回放中值得二次分发的高光节点（高弹幕/高停留/高成交/情绪高点/金句），输出切片清单+每条切片的二次分发文案与标题。判定规则见 `references/clip-mining.md`；调用 `scripts/clip_scorer.py` 可对各时段打分排序。

### 6. 场控 SOP
开播前 checklist、开播中各时段动作与节奏、突发应对（掉人/卡词/差评/违规预警/设备故障）、下播复盘模板。见 `references/sop-checklist.md`。

## 工作流决策树

按用户需求路由到对应能力与 reference：

- "帮我写直播脚本/直播话术/今晚怎么播" → 能力1，读 `references/script-structure.md`
- "拆解这场直播/这段回放怎么爆的/复盘" → 能力2，读 `references/replay-decomposition.md`
- "排品/几款怎么排/怎么排顺序" → 能力3，读 `references/product-lineup.md`，可选调 `scripts/generate_lineup.py`
- "憋单话术/逼单怎么说/怎么催单" → 能力4，读 `references/conversion-scripts.md`
- "切片/高光剪哪段/二次分发" → 能力5，读 `references/clip-mining.md`，可选调 `scripts/clip_scorer.py`
- "场控/开播前准备/突发怎么办/下播复盘" → 能力6，读 `references/sop-checklist.md`
- 综合运营需求 → 按开播前/中/后阶段串联对应能力

## 输出规范

- 脚本与话术：Markdown，含时间轴表与节奏标签列
- 排品表：优先 CSV（可导入表格），附 Markdown 说明
- 复盘/拆解报告：Markdown，含分段表、六维评分卡、Top3可借鉴话术、改进建议
- 切片清单：Markdown 表，含时间戳、时长、高光类型、分发标题、分发文案、推荐平台

## Resources

- `references/script-structure.md` — 直播脚本时间轴分段模型与单品讲解话术结构
- `references/replay-decomposition.md` — 回放拆解六步法与六维评分卡
- `references/product-lineup.md` — 款型分类、排品顺序、时长与价格节奏
- `references/conversion-scripts.md` — 憋单逼单返场救场话术库
- `references/clip-mining.md` — 高光判定维度与切片二次分发规则
- `references/sop-checklist.md` — 开播前/中/后场控SOP与突发应对
- `scripts/generate_lineup.py` — 输入商品清单 JSON，输出排品 CSV
- `scripts/clip_scorer.py` — 输入时段互动数据 JSON，输出高光节点评分排序
