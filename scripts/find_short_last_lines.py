"""Find paragraph-ending lines with only one or two words in a compiled PDF.

Usage:
    python find_short_last_lines.py paper.pdf [--max-words 2] [--max-ratio 0.3]

A line is reported when
  * it has at most --max-words words,
  * it is narrower than --max-ratio of the column's full line width, and
  * the line directly above it in the same column is (nearly) full width,
which is the visual signature of the last line of a justified paragraph.
Each hit prints the page, the short line, and the tail of the line above it
so the paragraph can be located in the .tex source.
"""

import argparse
import statistics
import sys
from collections import Counter

import pymupdf


def page_lines(page):
    """Return text lines as (x0, y0, x1, y1, text)."""
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(span["text"] for span in line["spans"]).strip()
            if text:
                x0, y0, x1, y1 = line["bbox"]
                lines.append((x0, y0, x1, y1, text))
    return lines


def column_margins(lines):
    """Left margins of text columns: frequent x0 values, at least 50pt apart."""
    counts = Counter(round(l[0]) for l in lines)
    margins = []
    for x, n in counts.most_common():
        if n < max(5, 0.1 * len(lines)):
            break
        if all(abs(x - m) > 50 for m in margins):
            margins.append(x)
    return sorted(margins)


def assign_column(x0, margins):
    candidates = [m for m in margins if x0 >= m - 3]
    return max(candidates) if candidates else None


def find(pdf_path, max_words, max_ratio, full_ratio):
    hits = []
    with pymupdf.open(pdf_path) as doc:
        for pno, page in enumerate(doc, start=1):
            lines = page_lines(page)
            margins = column_margins(lines)
            if not margins:
                continue
            by_col = {m: [] for m in margins}
            for l in lines:
                col = assign_column(l[0], margins)
                if col is not None:
                    by_col[col].append(l)
            for col, col_lines in by_col.items():
                if len(col_lines) < 5:
                    continue
                widths = sorted(l[2] - col for l in col_lines)
                full = widths[int(0.9 * (len(widths) - 1))]
                col_lines.sort(key=lambda l: (round(l[1]), l[0]))
                heights = [l[3] - l[1] for l in col_lines]
                gap_limit = 2.0 * statistics.median(heights)
                for prev, cur in zip(col_lines, col_lines[1:]):
                    words = cur[4].split()
                    if not words or len(words) > max_words:
                        continue
                    if cur[4].replace(".", "").isdigit():  # page number
                        continue
                    if abs(cur[0] - col) > 3:  # indented or centered
                        continue
                    if cur[1] - prev[3] > gap_limit:  # not the same paragraph
                        continue
                    if (cur[2] - col) > max_ratio * full:
                        continue
                    if (prev[2] - col) < full_ratio * full:
                        continue
                    hits.append((pno, cur[4], prev[4][-60:]))
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--max-words", type=int, default=2)
    ap.add_argument("--max-ratio", type=float, default=0.3)
    ap.add_argument("--full-ratio", type=float, default=0.95)
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    hits = find(args.pdf, args.max_words, args.max_ratio, args.full_ratio)
    for pno, short, above in hits:
        print(f"p.{pno}\t{short!r}\t<- ...{above}")
    print(f"{len(hits)} short last line(s) found")


if __name__ == "__main__":
    main()
