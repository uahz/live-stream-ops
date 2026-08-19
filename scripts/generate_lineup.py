#!/usr/bin/env python3
"""
直播排品表自动生成器
Live stream product lineup generator

输入：商品清单 JSON（stdin 或 --file）
输出：排品 CSV（stdout）或写文件（--out）

商品字段：
  name(必填), cost_price, sale_price, expected_conv(0-1), stock, type_hint(可选)

款型自动分类规则（无 type_hint 时）：
  - sale_price 最低的 20% 且 expected_conv 高 → 引流款
  - 毛利率 (sale-cost)/sale 最高 → 利润款
  - expected_conv 最高 → 爆款
  - sale_price 次低且限时 → 福利款
  - 其余 → 话题款

用法：
  python generate_lineup.py < products.json
  python generate_lineup.py --file products.json --out lineup.csv
"""

import sys
import json
import csv
import argparse
from io import StringIO


def classify_products(products):
    """自动款型分类（无 type_hint 时按规则推断）。"""
    n = len(products)
    if n == 0:
        return products

    prices = [p.get("sale_price", 0) for p in products]
    sorted_prices = sorted(prices)
    low_threshold_idx = max(1, int(n * 0.2))
    low_price_cutoff = sorted_prices[low_threshold_idx - 1] if sorted_prices else 0

    convs = [p.get("expected_conv", 0) for p in products]
    max_conv = max(convs) if convs else 0

    margins = [
        ((p.get("sale_price", 0) - p.get("cost_price", 0)) / p.get("sale_price", 1))
        if p.get("sale_price", 0) > 0 else 0
        for p in products
    ]
    max_margin = max(margins) if margins else 0

    assigned = []
    for i, p in enumerate(products):
        hint = p.get("type_hint")
        if hint:
            assigned.append(hint)
            continue
        if p.get("expected_conv", 0) == max_conv and max_conv > 0:
            assigned.append("爆款")
        elif margins[i] == max_margin and max_margin > 0:
            assigned.append("利润款")
        elif p.get("sale_price", 0) <= low_price_cutoff:
            assigned.append("引流款")
        else:
            assigned.append("话题款")

    for i, p in enumerate(products):
        p["assigned_type"] = assigned[i]
    return products


# 排品顺序与默认时长（分钟）
ORDER = ["引流款", "爆款", "福利款", "利润款", "话题款"]
DEFAULT_DURATION = {
    "引流款": 7,
    "福利款": 4,
    "爆款": 24,
    "利润款": 17,
    "话题款": 10,
}


def build_lineup(products):
    """按款型顺序排品、分配时长、估算 GMV。"""
    by_type = {t: [] for t in ORDER}
    for p in products:
        by_type.setdefault(p["assigned_type"], []).append(p)

    lineup = []
    seq = 1
    order_sequence = ["引流款", "爆款", "福利款", "利润款", "爆款", "话题款"]
    used_keys = set()
    for slot_type in order_sequence:
        bucket = by_type.get(slot_type, [])
        remaining = [p for p in bucket if id(p) not in used_keys]
        if not remaining:
            continue
        p = remaining[0]
        used_keys.add(id(p))
        duration = DEFAULT_DURATION.get(slot_type, 10)
        est_gmv = p.get("sale_price", 0) * p.get("expected_conv", 0) * p.get("stock", 0)
        lineup.append({
            "seq": seq,
            "slot": slot_type,
            "name": p.get("name", ""),
            "duration_min": duration,
            "sale_price": p.get("sale_price", 0),
            "stock": p.get("stock", 0),
            "est_gmv": round(est_gmv, 2),
            "talking_points": build_talking_points(p, slot_type),
        })
        seq += 1

    return lineup


def build_talking_points(p, slot_type):
    """按款型生成讲解要点提示。"""
    points = {
        "引流款": "低价聚人气、促首单、测在线",
        "爆款": "卖点三连+信任背书+价格反差+逼单三件套",
        "福利款": "限时限量促活、挽回掉人",
        "利润款": "深讲卖点+拉客单、趁热承接",
        "话题款": "新奇点/争议/测评、制造内容引流",
    }
    return points.get(slot_type, "")


def to_csv(lineup):
    out = StringIO()
    writer = csv.writer(out)
    writer.writerow(["序号", "款型", "款名", "时长min", "直播价", "库存", "预估GMV", "讲解要点"])
    for row in lineup:
        writer.writerow([
            row["seq"], row["slot"], row["name"], row["duration_min"],
            row["sale_price"], row["stock"], row["est_gmv"], row["talking_points"],
        ])
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description="直播排品表生成器")
    parser.add_argument("--file", help="商品清单 JSON 文件路径，缺省读 stdin")
    parser.add_argument("--out", help="输出 CSV 文件路径，缺省输出到 stdout")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else []

    if not isinstance(data, list):
        print("输入必须是商品数组 JSON", file=sys.stderr)
        sys.exit(1)

    products = classify_products(data)
    lineup = build_lineup(products)
    csv_text = to_csv(lineup)

    if args.out:
        with open(args.out, "w", encoding="utf-8-sig", newline="") as f:
            f.write(csv_text)
        print(f"排品表已写入 {args.out}，共 {len(lineup)} 款", file=sys.stderr)
    else:
        sys.stdout.write(csv_text)


if __name__ == "__main__":
    main()
