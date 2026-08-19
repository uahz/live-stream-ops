#!/usr/bin/env python3
"""
直播切片高光评分器
Live stream highlight clip scorer

输入：时段互动数据 JSON（stdin 或 --file）
输出：高光节点排序表（stdout）

输入 JSON 结构：
{
  "peaks_all": [800, 1200, 950, 1500, 1100],   # 全场各时段在线峰值（用于算前20%阈值）
  "avg_comments": 80,                           # 全场平均弹幕密度（用于算1.5倍阈值）
  "segments": [
    {"segment":1,"start":"00:15:00","end":"00:18:00","name":"款A",
     "online_peak":1500,"online_avg":1100,"comments":180,"gmv":3000}
  ]
}

输出：每段命中维度数、得分、推荐切片长度、是否为高光候选

用法：
  python clip_scorer.py < segments.json
  python clip_scorer.py --file segments.json
"""

import sys
import json
import argparse


def calc_thresholds(peaks_all, avg_comments):
    """算本场阈值：在线前20%、弹幕1.5倍。"""
    if peaks_all:
        sorted_peaks = sorted(peaks_all, reverse=True)
        top20_count = max(1, int(len(sorted_peaks) * 0.2))
        online_threshold = sorted_peaks[top20_count - 1]
    else:
        online_threshold = 0
    comments_threshold = (avg_comments or 0) * 1.5
    return online_threshold, comments_threshold


def score_segment(seg, online_threshold, comments_threshold, total_gmv, total_duration_min):
    """算单段得分：命中维度数 * 权重 + 推荐切片长度。"""
    hits = []
    online_peak = seg.get("online_peak", 0)
    comments = seg.get("comments", 0)
    gmv = seg.get("gmv", 0)

    # 维度1：在线峰值段
    if online_peak >= online_threshold and online_threshold > 0:
        hits.append("在线峰值")
    # 维度2：高弹幕段
    if comments >= comments_threshold and comments_threshold > 0:
        hits.append("高弹幕")
    # 维度3：高成交段（GMV集中度 ≥ 时长占比1.5倍）
    if total_gmv > 0:
        seg_gmv_ratio = gmv / total_gmv
        # 用段时长占比近似（这里简化：按段数均分估）
        # 严格版需输入每段时长，此处用 gmv 绝对值靠前的判断
        if seg_gmv_ratio >= 0.2:  # 单段贡献全场的20%以上算高成交
            hits.append("高成交")
    # 维度4：情绪高点（弹幕密度绝对值高）
    if comments >= 150:
        hits.append("情绪高点")

    score = len(hits) * 25  # 每维25分，满分100
    is_highlight = len(hits) >= 2

    # 推荐切片长度：高光维度越多越短（精华浓缩）
    if len(hits) >= 3:
        clip_len = "20-30s"
    elif len(hits) == 2:
        clip_len = "25-35s"
    elif len(hits) == 1:
        clip_len = "30-45s"
    else:
        clip_len = "-"

    return {
        "segment": seg.get("segment"),
        "start": seg.get("start"),
        "end": seg.get("end"),
        "name": seg.get("name"),
        "online_peak": online_peak,
        "comments": comments,
        "gmv": gmv,
        "hits": hits,
        "score": score,
        "is_highlight": is_highlight,
        "recommended_clip": clip_len,
    }


def main():
    parser = argparse.ArgumentParser(description="直播切片高光评分器")
    parser.add_argument("--file", help="时段数据 JSON 文件路径，缺省读 stdin")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}

    peaks_all = data.get("peaks_all", [])
    avg_comments = data.get("avg_comments", 0)
    segments = data.get("segments", [])

    online_threshold, comments_threshold = calc_thresholds(peaks_all, avg_comments)
    total_gmv = sum(s.get("gmv", 0) for s in segments)

    results = [
        score_segment(s, online_threshold, comments_threshold, total_gmv, 0)
        for s in segments
    ]
    results.sort(key=lambda r: r["score"], reverse=True)

    print(f"本场阈值：在线峰值≥{online_threshold}，弹幕密度≥{comments_threshold:.0f}")
    print(f"{'段号':<6}{'时段':<20}{'款名':<12}{'在线峰':<8}{'弹幕':<8}{'GMV':<10}{'命中维度':<20}{'得分':<6}{'切片长度':<10}{'高光'}")
    print("-" * 110)
    for r in results:
        flag = "★" if r["is_highlight"] else ""
        hits_str = "/".join(r["hits"]) if r["hits"] else "-"
        print(f"{r['segment']:<6}{r['start']}-{r['end']:<14}{r['name']:<12}{r['online_peak']:<8}{r['comments']:<8}{r['gmv']:<10}{hits_str:<20}{r['score']:<6}{r['recommended_clip']:<10}{flag}")

    highlights = [r for r in results if r["is_highlight"]]
    print(f"\n高光候选 {len(highlights)} 段（★标记），按得分降序排列。")


if __name__ == "__main__":
    main()
