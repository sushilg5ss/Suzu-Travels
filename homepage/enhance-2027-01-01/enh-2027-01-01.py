#!/usr/bin/env python3
"""Homepage Enhancement 2027-01-01 (night): phone CLS fix.

The CEO Desk's 31 Dec block <style id="szui27-css"> (brand bottom bar #szcta, #plan-trip spacing,
folded guide groups, .tpe-quick one-line row) sits just before </body>. The page is ~940 KB, so
phones paint before that CSS arrives; then the fixed bottom bar grows 72 -> 91 px and #plan-trip /
the hero move: lab CLS 0.118 (Pixel 7, 4x CPU). Moving the SAME bytes into <head>, right after
#nz-head-css, gives the final geometry at first paint: CLS 0.0013.

Block content is unchanged (byte-identical), only its position moves; same id.
Usage: python3 enh-2027-01-01.py before.html after.html
"""
import sys

HEAD_ANCHOR = '<link rel="stylesheet" href="/nz/home-head.96dae9d9.css" id="nz-head-css">'
START = '<style id="szui27-css">'


def main(src, dst):
    h = open(src, encoding='utf-8').read()
    assert h.count(START) == 1, 'szui27-css missing or duplicated'
    assert h.count(HEAD_ANCHOR) == 1, 'head anchor not unique'
    i = h.find(START)
    e = h.find('</style>', i) + len('</style>')
    blk = h[i:e]
    head_end = h.find('</head>')
    if i < head_end:
        print('already in head, nothing to do')
        open(dst, 'w', encoding='utf-8', newline='').write(h)
        return
    # remove from the end of <body> (keep surrounding whitespace tidy: drop one preceding newline)
    pre = i - 1 if h[i - 1] == '\n' else i
    h = h[:pre] + h[e:]
    # insert right after the head stylesheet (so it still wins over home-head css, as before)
    a = h.find(HEAD_ANCHOR) + len(HEAD_ANCHOR)
    h = h[:a] + '\n' + blk + h[a:]
    assert h.count(START) == 1 and h.find(START) < h.find('</head>')
    open(dst, 'w', encoding='utf-8', newline='').write(h)
    print('ok moved', len(blk), 'chars')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
