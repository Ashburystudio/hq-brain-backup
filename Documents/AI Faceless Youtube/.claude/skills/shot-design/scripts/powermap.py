#!/usr/bin/env python3
"""Render power-map states from 06-powermap.json to 1920x1080 PNGs (+ optional contact sheet).

Usage: powermap.py MAP.json --out DIR [--sheet] [--state state-03] [--root .]
Needs Pillow (pip install pillow). New/changed edges and highlighted nodes are drawn in the
accent colour; every edge should carry a "fact" id (warned if missing).
Exit 1 on schema errors.
"""
import argparse, json, math, os, sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("error: needs Pillow — pip install pillow")

SS = 2  # supersampling factor
DEFAULT_PALETTE = {"background": "#F4EFE6", "ink": "#1E1E24", "accent": "#E4572E", "ownership": "#1E1E24",
                   "board": "#3A6EA5", "money": "#2E8B57", "control": "#8E44AD", "muted": "#B8B2A7"}
NODE_TYPES = {"company", "family", "person", "fund", "regulator", "bank"}
EDGE_TYPES = {"ownership", "board", "money", "control"}
FONT_FALLBACKS = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/Library/Fonts/Arial Bold.ttf",
                  "/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
                  "DejaVuSans-Bold.ttf", "Arial Bold.ttf", "arialbd.ttf"]


def font(path, size, root):
    cands = ([os.path.join(root, path), path] if path else []) + FONT_FALLBACKS
    for c in cands:
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def validate(m):
    errs, warns = [], []
    ids = set()
    for n in m.get("nodes", []):
        if n.get("id") in ids:
            errs.append(f"duplicate node id {n.get('id')}")
        ids.add(n.get("id"))
        if n.get("type") not in NODE_TYPES:
            errs.append(f"node {n.get('id')}: type must be one of {sorted(NODE_TYPES)}")
        if not (0 <= n.get("x", -1) <= 1 and 0 <= n.get("y", -1) <= 1):
            errs.append(f"node {n.get('id')}: x,y must be fractions 0..1")
        if len(n.get("label", "")) > 24:
            warns.append(f"node {n['id']}: label over 24 chars")
    seen = set()
    for s in m.get("states", []):
        if s.get("id") in seen:
            errs.append(f"duplicate state id {s.get('id')}")
        seen.add(s.get("id"))
        for nid in s.get("show", []) + s.get("highlight", []):
            if nid not in ids:
                errs.append(f"{s.get('id')}: unknown node {nid}")
        for e in s.get("edges", []):
            if e.get("type") not in EDGE_TYPES:
                errs.append(f"{s.get('id')}: edge type must be one of {sorted(EDGE_TYPES)}")
            for k in ("from", "to"):
                if e.get(k) not in ids:
                    errs.append(f"{s.get('id')}: edge {k} unknown node {e.get(k)}")
                elif e.get(k) not in s.get("show", []):
                    errs.append(f"{s.get('id')}: edge uses node {e.get(k)} not listed in 'show'")
            if not e.get("fact"):
                warns.append(f"{s.get('id')}: edge {e.get('from')}->{e.get('to')} has no fact id")
            if len(e.get("label", "")) > 16:
                warns.append(f"{s.get('id')}: edge label over 16 chars")
    if not m.get("states"):
        errs.append("no states")
    cw, ch = m.get("canvas", {}).get("w", 1920), m.get("canvas", {}).get("h", 1080)
    pos = {n.get("id"): (n.get("x", 0) * cw, n.get("y", 0) * ch) for n in m.get("nodes", [])}
    near = set()
    for s in m.get("states", []):
        sh = [i for i in s.get("show", []) if i in pos]
        for i, a in enumerate(sh):
            for b in sh[i + 1:]:
                la = max(150, 18 * len(next(n["label"] for n in m["nodes"] if n["id"] == a)))
                lb = max(150, 18 * len(next(n["label"] for n in m["nodes"] if n["id"] == b)))
                dx, dy = abs(pos[a][0] - pos[b][0]), abs(pos[a][1] - pos[b][1])
                side_by_side = dy < 140 and dx < (la + lb) / 2 + 60
                if (side_by_side or math.dist(pos[a], pos[b]) < 0.15 * min(cw, ch)) and (a, b) not in near:
                    near.add((a, b))
                    warns.append(f"nodes {a} and {b} are crowded — labels or edge labels may overlap; spread them out")
    return errs, warns


def edge_key(e):
    return (e["from"], e["to"], e["type"])


def shape(d, kind, cx, cy, r, fill, outline, w):
    if kind == "company":
        d.rounded_rectangle([cx - r * 1.5, cy - r * 0.8, cx + r * 1.5, cy + r * 0.8], radius=r * 0.3, fill=fill, outline=outline, width=w)
        return r * 1.5, r * 0.8
    if kind == "family":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=w)
        d.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78], outline=outline, width=w)
        return r, r
    if kind == "person":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=w)
        return r, r
    if kind == "fund":
        pts = [(cx + r * 1.1 * math.cos(math.radians(a)), cy + r * 1.1 * math.sin(math.radians(a))) for a in range(0, 360, 60)]
        d.polygon(pts, fill=fill, outline=outline, width=w)
        return r * 1.1, r
    if kind == "regulator":
        d.rectangle([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=w)
        return r, r
    pts = [(cx, cy - r * 1.2), (cx + r * 1.2, cy), (cx, cy + r * 1.2), (cx - r * 1.2, cy)]
    d.polygon(pts, fill=fill, outline=outline, width=w)
    return r * 1.2, r * 1.2


HALF = {"company": (1.5, 0.8), "family": (1.0, 1.0), "person": (1.0, 1.0), "fund": (1.1, 1.0),
        "regulator": (1.0, 1.0), "bank": (1.2, 1.2)}


def node_box(d, n, r, f_node, SSv):
    """(left, top, right, bottom) extents from the node centre, including the label below it."""
    hw, hh = HALF[n["type"]]
    tb = d.textbbox((0, 0), n["label"], font=f_node)
    lw = (tb[2] - tb[0]) / 2
    return (max(hw * r, lw), hh * r, max(hw * r, lw), hh * r + 14 * SSv + (tb[3] - tb[1]) + 6 * SSv)


def clip(box, dx, dy):
    """Distance from the node centre to the edge of its box along unit vector (dx,dy)."""
    l, t, r, b = box
    tx = (r / dx if dx > 0 else l / -dx) if dx else 1e9
    ty = (b / dy if dy > 0 else t / -dy) if dy else 1e9
    return min(tx, ty)


def dashed(d, p1, p2, color, w, dash, gap):
    L = math.dist(p1, p2)
    if L == 0:
        return
    ux, uy = (p2[0] - p1[0]) / L, (p2[1] - p1[1]) / L
    t = 0
    while t < L:
        a = (p1[0] + ux * t, p1[1] + uy * t)
        b = (p1[0] + ux * min(t + dash, L), p1[1] + uy * min(t + dash, L))
        d.line([a, b], fill=color, width=w)
        t += dash + gap


def arrow(d, p2, ux, uy, color, size):
    left = (p2[0] - ux * size - uy * size * 0.55, p2[1] - uy * size + ux * size * 0.55)
    right = (p2[0] - ux * size + uy * size * 0.55, p2[1] - uy * size - ux * size * 0.55)
    d.polygon([p2, left, right], fill=color)


def render(m, state, prev, root):
    W, H = m.get("canvas", {}).get("w", 1920) * SS, m.get("canvas", {}).get("h", 1080) * SS
    pal = {**DEFAULT_PALETTE, **m.get("palette", {})}
    c = {k: hexrgb(v) for k, v in pal.items()}
    img = Image.new("RGB", (W, H), c["background"])
    d = ImageDraw.Draw(img)
    f_node = font(m.get("font"), 30 * SS, root)
    f_edge = font(m.get("font"), 24 * SS, root)
    f_cap = font(m.get("font"), 44 * SS, root)
    f_small = font(m.get("font"), 20 * SS, root)
    nodes = {n["id"]: n for n in m["nodes"]}
    show = state.get("show", [])
    prev_edges = {edge_key(e): e.get("label") for e in (prev or {}).get("edges", [])}
    r = 46 * SS
    geo = {}
    for nid in show:
        n = nodes[nid]
        geo[nid] = (n["x"] * W, n["y"] * H)
    boxes = {nid: node_box(d, nodes[nid], r, f_node, SS) for nid in show}
    # edges first
    for e in state.get("edges", []):
        (x1, y1), (x2, y2) = geo[e["from"]], geo[e["to"]]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        k = edge_key(e)
        new = prev is not None and (k not in prev_edges or prev_edges[k] != e.get("label"))
        col = c["accent"] if new else c[e["type"]]
        w = (9 if new else 6) * SS
        s1 = clip(boxes[e["from"]], ux, uy) + 10 * SS
        s2 = clip(boxes[e["to"]], -ux, -uy) + 14 * SS
        p1, p2 = (x1 + ux * s1, y1 + uy * s1), (x2 - ux * s2, y2 - uy * s2)
        if e["type"] == "ownership":
            d.line([p1, p2], fill=col, width=w); arrow(d, p2, ux, uy, col, 26 * SS)
        elif e["type"] == "board":
            dashed(d, p1, p2, col, w, 26 * SS, 16 * SS)
        elif e["type"] == "money":
            dashed(d, p1, p2, col, w, 6 * SS, 14 * SS); arrow(d, p2, ux, uy, col, 26 * SS)
        else:  # control: double line
            off = 6 * SS
            for sgn in (-1, 1):
                d.line([(p1[0] - uy * off * sgn, p1[1] + ux * off * sgn), (p2[0] - uy * off * sgn, p2[1] + ux * off * sgn)], fill=col, width=w - 2 * SS)
        if e.get("label"):
            mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
            tb = d.textbbox((0, 0), e["label"], font=f_edge)
            tw, th = tb[2] - tb[0], tb[3] - tb[1]
            pad = 10 * SS
            d.rounded_rectangle([mx - tw / 2 - pad, my - th / 2 - pad, mx + tw / 2 + pad, my + th / 2 + pad], radius=12 * SS,
                                fill=c["background"], outline=col, width=3 * SS)
            d.text((mx - tw / 2, my - th / 2 - tb[1]), e["label"], font=f_edge, fill=col)
    # nodes
    for nid in show:
        n = nodes[nid]
        x, y = geo[nid]
        hl = nid in state.get("highlight", [])
        outline = c["accent"] if hl else c["ink"]
        hwid, hh = shape(d, n["type"], x, y, r, c["background"], outline, (8 if hl else 5) * SS)
        icon = n.get("icon")
        if icon and os.path.exists(os.path.join(root, icon)):
            ic = Image.open(os.path.join(root, icon)).convert("RGBA")
            size = int(r * 1.3)
            ic.thumbnail((size, size))
            img.paste(ic, (int(x - ic.width / 2), int(y - ic.height / 2)), ic)
        tb = d.textbbox((0, 0), n["label"], font=f_node)
        tw = tb[2] - tb[0]
        d.text((x - tw / 2, y + hh + 14 * SS), n["label"], font=f_node, fill=outline)
    # caption, title, legend
    if state.get("caption"):
        d.text((60 * SS, 40 * SS), state["caption"], font=f_cap, fill=c["ink"])
    if m.get("title"):
        tb = d.textbbox((0, 0), m["title"], font=f_small)
        d.text((W - 60 * SS - (tb[2] - tb[0]), 50 * SS), m["title"], font=f_small, fill=c["muted"])
    lx, ly = 60 * SS, H - 60 * SS
    step = 300 * SS if W >= 1400 * SS else 240 * SS
    if W < 1400 * SS:
        ly = H - 110 * SS
    for t, name in [("ownership", "ownership"), ("board", "board seat"), ("money", "money"), ("control", "control")]:
        p1, p2 = (lx, ly), (lx + 60 * SS, ly)
        if t == "ownership":
            d.line([p1, p2], fill=c[t], width=5 * SS)
        elif t == "board":
            dashed(d, p1, p2, c[t], 5 * SS, 14 * SS, 9 * SS)
        elif t == "money":
            dashed(d, p1, p2, c[t], 5 * SS, 5 * SS, 9 * SS)
        else:
            d.line([(p1[0], p1[1] - 5 * SS), (p2[0], p2[1] - 5 * SS)], fill=c[t], width=4 * SS)
            d.line([(p1[0], p1[1] + 5 * SS), (p2[0], p2[1] + 5 * SS)], fill=c[t], width=4 * SS)
        d.text((lx + 72 * SS, ly - 14 * SS), name, font=f_small, fill=c["ink"])
        lx += step
        if lx + step > W:
            lx, ly = 60 * SS, ly + 50 * SS
    return img.resize((W // SS, H // SS), Image.LANCZOS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("map")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sheet", action="store_true", help="also write map-sheet.png (all states, for G2)")
    ap.add_argument("--state", help="render only this state id")
    ap.add_argument("--root", default=".", help="project root for font/icon paths")
    a = ap.parse_args()
    with open(a.map, encoding="utf-8") as f:
        m = json.load(f)
    errs, warns = validate(m)
    for w in warns:
        print("WARN " + w)
    if errs:
        for e in errs:
            print("ERROR " + e)
        sys.exit(1)
    os.makedirs(a.out, exist_ok=True)
    outs, prev = [], None
    for s in m["states"]:
        if not a.state or s["id"] == a.state:
            img = render(m, s, prev, a.root)
            p = os.path.join(a.out, f"{s['id']}.png")
            img.save(p)
            outs.append((p, img))
            print(f"wrote {p}")
        prev = s
    if a.sheet and outs:
        cols = 4
        tw, th = 480, 270
        rows = math.ceil(len(outs) / cols)
        sheet = Image.new("RGB", (cols * tw + (cols + 1) * 10, rows * (th + 30) + 10), (40, 40, 40))
        d = ImageDraw.Draw(sheet)
        for i, (p, img) in enumerate(outs):
            x, y = 10 + (i % cols) * (tw + 10), 10 + (i // cols) * (th + 30)
            sheet.paste(img.resize((tw, th), Image.LANCZOS), (x, y))
            d.text((x, y + th + 4), os.path.basename(p)[:-4], fill=(230, 230, 230))
        sp = os.path.join(a.out, "map-sheet.png")
        sheet.save(sp)
        print(f"wrote {sp}")


if __name__ == "__main__":
    main()
