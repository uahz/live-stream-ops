# Live Stream Ops · 直播运营工具集

> WorkBuddy Skill — 把"开播前 → 开播中 → 下播后"的直播运营工作流结构化产出。

面向抖音 / 视频号 / 快手 / 淘宝直播主播与运营的直播全流程工具集。输出可直接照着用的脚本、排品表、逼单话术、切片清单和复盘报告，而非泛泛建议。

## 核心能力

1. **直播脚本生成** — 分时段脚本（暖场 → 讲解 → 逼单 → 返场 → 收尾），每段含话术 / 动作 / 节奏标签
2. **直播回放拆解** — 转写 → 分段 → 指标提取 → 爆款归因 → 六维评分 → 可借鉴策略
3. **排品表生成** — 款型分类 + 排顺序 + 时长分配 + GMV 估算，可脚本自动产出 CSV
4. **憋单逼单话术** — 按场景（聚人气 / 憋价 / 逼单 / 返场 / 救场）的话术模板库
5. **直播切片挖掘** — 高光判定 + 评分排序 + 二次分发文案
6. **场控 SOP** — 开播前 / 中 / 后 checklist + 突发应对 + 复盘模板

## 文件结构

```
live-stream-ops/
├── SKILL.md                    # Skill 主文件（WorkBuddy 识别入口）
├── README.md
├── references/
│   ├── script-structure.md     # 脚本结构模板
│   ├── replay-decomposition.md # 回放拆解方法论
│   ├── product-lineup.md       # 排品策略
│   ├── conversion-scripts.md   # 憋单逼单话术库
│   ├── clip-mining.md          # 切片挖掘规则
│   └── sop-checklist.md        # 场控 SOP
└── scripts/
    ├── generate_lineup.py      # 排品表自动生成器
    └── clip_scorer.py          # 切片高光评分器
```

## 安装

### 方式一：WorkBuddy 安装
下载 `live-stream-ops.zip`，在 WorkBuddy 的技能管理中安装。

### 方式二：手动放入
将本目录放入 `~/.workbuddy/skills/live-stream-ops/`，WorkBuddy 自动识别。

## 脚本用法

```bash
# 排品表生成（输入商品清单 JSON，输出 CSV）
python scripts/generate_lineup.py < products.json
python scripts/generate_lineup.py --file products.json --out lineup.csv

# 切片高光评分（输入时段互动数据 JSON，输出排序表）
python scripts/clip_scorer.py < segments.json
```

## 触发词

直播脚本 / 直播话术 / 直播复盘 / 直播回放拆解 / 排品表 / 憋单 / 逼单 / 返场 / 直播切片 / 场控 / 直播 SOP / 直播运营 / 直播带货

## License

MIT
