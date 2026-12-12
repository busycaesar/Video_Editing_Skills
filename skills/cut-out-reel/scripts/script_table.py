#!/usr/bin/env python3
"""Number every line of a transcript so a person can pick a reel by row, and turn their picks
into reel ranges with exact lengths.

    python3 scripts/script_table.py WORK/transcript.json --sections sections.json --out full-script.md
    python3 scripts/script_table.py WORK/transcript.json --sections sections.json --picks picks.json \
        --speed 1.25 --ranges-out ranges.json

sections.json: [[0, "Intro"], [31.2, "Tech projects"], ...]   (source time where each section or
goal starts; rows never cross a section start)
picks.json:    {"1": null, "30": "says trying to get a bit deeper into it", ...}
               null keeps the whole row; a phrase keeps only those exact words of the row.

The table lists every word as transcribed, its row number, start time and how long the row
takes at --speed. --picks prints the kept words per row and section with their lengths and
writes the merged source ranges for reel.json. Standard library only.
"""
import argparse, json, re, sys


def mmss(t):
    return "%d:%04.1f" % (int(t // 60), t % 60)


def clean(s):
    return re.sub(r"[^\w']", "", s.lower())


def build_rows(words, starts):
    def section(t):
        return max(i for i, s in enumerate(starts) if t >= s - 0.01)
    groups = {}
    for i, w in enumerate(words):
        groups.setdefault(section(w["start"]), []).append(i)
    rows = []  # (section index, [word indices])
    for k in sorted(groups):
        ids, cur = groups[k], []
        for j, i in enumerate(ids):
            cur.append(i)
            nxt = words[ids[j + 1]] if j + 1 < len(ids) else None
            if (nxt is None or words[i]["w"][-1:] in ".?!" or nxt["start"] - words[i]["end"] > 0.8
                    or len(cur) >= 28):
                rows.append((k, cur))
                cur = []
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("--sections", help="JSON list of [start_seconds, label]")
    ap.add_argument("--speed", type=float, default=1.25)
    ap.add_argument("--out", help="write the numbered table (markdown) here")
    ap.add_argument("--picks", help="JSON object {row: null | phrase}")
    ap.add_argument("--ranges-out", help="write the merged source ranges here")
    a = ap.parse_args()
    words = json.load(open(a.transcript, encoding="utf-8"))["words"]
    sections = json.load(open(a.sections, encoding="utf-8")) if a.sections else [[0, "Transcript"]]
    sections = sorted((float(t), label) for t, label in sections)
    rows = build_rows(words, [t for t, _ in sections])
    dur = lambda ids: (words[ids[-1]]["end"] - words[ids[0]]["start"]) / a.speed

    if a.out:
        out = [f"# Full script\n\nEvery word as transcribed. \"Reel\" is the row's length at {a.speed:g}x.\n"]
        last = None
        for n, (k, ids) in enumerate(rows, 1):
            if k != last:
                total = sum(dur(r) for kk, r in rows if kk == k)
                out += ["", f"## {sections[k][1]} ({mmss(words[ids[0]]['start'])}, about {total:.0f}s)", "",
                        "| # | Time | Words | Reel |", "|---|---|---|---|"]
                last = k
            text = " ".join(words[i]["w"] for i in ids)
            out.append(f"| {n} | {mmss(words[ids[0]]['start'])} | {text} | {dur(ids):.1f}s |")
        whole = sum(dur(r) for _, r in rows)
        out.append(f"\nEverything at {a.speed:g}x, without pauses: about {whole:.0f}s.")
        open(a.out, "w", encoding="utf-8").write("\n".join(out) + "\n")
        print(a.out)

    if a.picks:
        picks = {int(k): v for k, v in json.load(open(a.picks, encoding="utf-8")).items()}
        keep, by_section = [], {}
        for r in sorted(picks):
            if not 1 <= r <= len(rows):
                sys.exit(f"row {r} does not exist (1-{len(rows)})")
            k, ids = rows[r - 1]
            if picks[r]:
                p = [clean(x) for x in picks[r].split()]
                ws = [clean(words[i]["w"]) for i in ids]
                hit = [j for j in range(len(ws) - len(p) + 1) if ws[j:j + len(p)] == p]
                if not hit:
                    sys.exit(f"row {r}: \"{picks[r]}\" is not in: {' '.join(words[i]['w'] for i in ids)}")
                ids = ids[hit[0]:hit[0] + len(p)]
            keep += ids
            by_section.setdefault(k, []).append((r, ids))
        grand = 0.0
        for k in sorted(by_section):
            items = by_section[k]
            total = sum(dur(ids) for _, ids in items)
            grand += total
            print(f"## {sections[k][1]}: {total:.1f}s")
            for r, ids in items:
                print(f"| {r} | {' '.join(words[i]['w'] for i in ids)} | {dur(ids):.1f}s |")
        print(f"Rows add up to {grand:.1f}s at {a.speed:g}x; the plan adds the short beats between clips.")
        ranges = []
        for i in sorted(set(keep)):
            if ranges and ranges[-1][1] == i - 1:
                ranges[-1][1] = i
            else:
                ranges.append([i, i])
        spans = [[round(words[x]["start"] - 0.01, 2), round(words[y]["end"] + 0.01, 2)] for x, y in ranges]
        if a.ranges_out:
            json.dump(spans, open(a.ranges_out, "w", encoding="utf-8"))
            print(a.ranges_out)


if __name__ == "__main__":
    main()
