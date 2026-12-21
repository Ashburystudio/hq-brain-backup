import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import {DEFAULT_PALETTE, Frame, Palette, clamp, textWidth, useBibleFont} from './shared';

export type MapNode = {id: string; label: string; type: string; x: number; y: number; icon?: string};
export type MapEdge = {from: string; to: string; type: string; label?: string; fact?: string};
export type MapState = {id: string; block?: string; caption?: string; show: string[]; edges: MapEdge[]; highlight?: string[]};
export type MapJson = {title?: string; palette?: Partial<Palette>; nodes: MapNode[]; states: MapState[]};

/** Seconds from the start of the shot. Written by render_motion.py, which also turns it into sound cues. */
export type Schedule = {
  nodes: Record<string, number>; // new node id -> appear time
  edges: Record<string, number>; // new/changed edge key -> draw start
  draw: number; // seconds a line takes to draw
  fadeOut: number; // seconds for removed items to fade
  highlight: number; // time highlighted nodes pulse
};

export type PowerMapProps = Frame & {map: MapJson; state: string; font?: string; schedule?: Schedule; push?: number};

export const edgeKey = (e: MapEdge) => `${e.from}>${e.to}:${e.type}`;

const LEGEND: Record<string, string> = {ownership: 'owns', board: 'board seat', money: 'money', control: 'control'};

type Geo = {cx: number; cy: number; hw: number; hh: number; shape: string; r: number};

const geometry = (n: MapNode, W: number, H: number, fs: number): Geo => {
  const cx = n.x * W;
  const cy = n.y * H;
  if (n.type === 'person') {
    const r = fs * 1.6;
    return {cx, cy, hw: r, hh: r, shape: 'person', r};
  }
  const w = Math.max(fs * 6, textWidth(n.label, fs) + fs * 1.8);
  const h = fs * 2.3;
  return {cx, cy, hw: w / 2, hh: h / 2, shape: n.type, r: 0};
};

/** Point where the line from the node centre in direction (dx, dy) leaves the node's outline. */
const exitPoint = (g: Geo, dx: number, dy: number, pad: number): [number, number] => {
  const ax = Math.abs(dx) || 1e-6;
  const ay = Math.abs(dy) || 1e-6;
  let s: number;
  if (g.shape === 'person') s = g.r;
  else if (g.shape === 'bank') s = 1 / (ax / (g.hw * 1.25) + ay / (g.hh * 1.45));
  else if (g.shape === 'fund') s = Math.min((g.hw * 1.1) / ax, g.hh / ay);
  else if (g.shape === 'family') s = Math.min((g.hw + pad * 0.6) / ax, (g.hh + pad * 0.6) / ay);
  else s = Math.min(g.hw / ax, g.hh / ay);
  return [g.cx + dx * (s + pad), g.cy + dy * (s + pad)];
};

const NodeShape: React.FC<{n: MapNode; g: Geo; fs: number; pal: Palette; stroke: string; sw: number; font: string}> = ({
  n,
  g,
  fs,
  pal,
  stroke,
  sw,
  font,
}) => {
  const {cx, cy, hw, hh} = g;
  const label = (
    <text
      x={cx}
      y={g.shape === 'person' ? cy + g.r + fs * 1.15 : cy + fs * 0.36}
      textAnchor="middle"
      fontSize={fs}
      fontWeight={600}
      fill={pal.ink}
      fontFamily={font}
    >
      {n.label}
    </text>
  );
  const common = {fill: pal.background, stroke, strokeWidth: sw};
  switch (g.shape) {
    case 'person':
      return (
        <g>
          <defs>
            <clipPath id={`clip-${n.id}`}>
              <circle cx={cx} cy={cy} r={g.r - sw / 2} />
            </clipPath>
          </defs>
          <circle cx={cx} cy={cy} r={g.r} {...common} />
          {n.icon ? (
            <Img
              src={staticFile(n.icon)}
              // @ts-expect-error SVG image attributes
              x={cx - g.r}
              y={cy - g.r}
              width={g.r * 2}
              height={g.r * 2}
              clipPath={`url(#clip-${n.id})`}
            />
          ) : null}
          {label}
        </g>
      );
    case 'family': {
      const o = fs * 0.24;
      return (
        <g>
          <rect x={cx - hw - o} y={cy - hh - o} width={(hw + o) * 2} height={(hh + o) * 2} rx={hh + o} {...common} />
          <rect x={cx - hw} y={cy - hh} width={hw * 2} height={hh * 2} rx={hh} {...common} />
          {label}
        </g>
      );
    }
    case 'fund': {
      const k = hw * 1.1;
      const pts = [
        [cx - k, cy],
        [cx - hw * 0.9, cy - hh],
        [cx + hw * 0.9, cy - hh],
        [cx + k, cy],
        [cx + hw * 0.9, cy + hh],
        [cx - hw * 0.9, cy + hh],
      ];
      return (
        <g>
          <polygon points={pts.map((p) => p.join(',')).join(' ')} {...common} />
          {label}
        </g>
      );
    }
    case 'bank': {
      const a = hw * 1.25;
      const b = hh * 1.45;
      return (
        <g>
          <polygon points={`${cx - a},${cy} ${cx},${cy - b} ${cx + a},${cy} ${cx},${cy + b}`} {...common} />
          {label}
        </g>
      );
    }
    case 'regulator':
      return (
        <g>
          <rect x={cx - hw} y={cy - hh} width={hw * 2} height={hh * 2} rx={0} {...common} />
          {label}
        </g>
      );
    default:
      return (
        <g>
          <rect x={cx - hw} y={cy - hh} width={hw * 2} height={hh * 2} rx={fs * 0.45} {...common} />
          {label}
        </g>
      );
  }
};

const Arrow: React.FC<{x: number; y: number; dx: number; dy: number; size: number; color: string; opacity: number}> = ({
  x,
  y,
  dx,
  dy,
  size,
  color,
  opacity,
}) => {
  const px = -dy;
  const py = dx;
  const bx = x - dx * size;
  const by = y - dy * size;
  const pts = `${x},${y} ${bx + px * size * 0.5},${by + py * size * 0.5} ${bx - px * size * 0.5},${by - py * size * 0.5}`;
  return <polygon points={pts} fill={color} opacity={opacity} />;
};

export const PowerMap: React.FC<PowerMapProps> = ({map, state, font, schedule, push = 0.04, duration, fps, width: W, height: H}) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  const family = useBibleFont(font);
  const pal: Palette = {...DEFAULT_PALETTE, ...(map.palette || {})};
  const vertical = H > W; // 9:16 version for Shorts: bigger type, caption below the top UI zone, no legend
  const fs = Math.min(W, H) * (vertical ? 0.034 : 0.026);

  const idx = map.states.findIndex((s) => s.id === state);
  if (idx < 0) throw new Error(`state ${state} is not in the map`);
  const cur = map.states[idx];
  const prev = idx > 0 ? map.states[idx - 1] : null;
  const nodesById = Object.fromEntries(map.nodes.map((n) => [n.id, n]));
  const geo = Object.fromEntries(map.nodes.map((n) => [n.id, geometry(n, W, H, fs)]));

  const prevShow = new Set(prev ? prev.show : []);
  const prevEdges = new Map((prev ? prev.edges : []).map((e) => [edgeKey(e), e]));
  const curEdgeKeys = new Set(cur.edges.map(edgeKey));
  const removedNodes = prev ? prev.show.filter((id) => !cur.show.includes(id)) : [];
  const removedEdges = prev ? prev.edges.filter((e) => !curEdgeKeys.has(edgeKey(e))) : [];
  const sched: Schedule = schedule || {nodes: {}, edges: {}, draw: 0.5, fadeOut: 0.35, highlight: 0.2};
  const highlight = new Set(cur.highlight || []);

  // Slow push toward the highlighted nodes (or the centre).
  const hl = (cur.highlight || []).filter((id) => geo[id]);
  const ox = hl.length ? hl.reduce((a, id) => a + geo[id].cx, 0) / hl.length : W / 2;
  const oy = hl.length ? hl.reduce((a, id) => a + geo[id].cy, 0) / hl.length : H / 2;
  const scale = 1 + push * clamp(t / Math.max(duration, 0.1), 0, 1);

  const fadeOut = interpolate(t, [0, sched.fadeOut], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  // Parallel edges between the same two nodes are spread apart.
  const allEdges = [...cur.edges.map((e) => ({e, removed: false})), ...removedEdges.map((e) => ({e, removed: true}))];
  const pairCount: Record<string, number> = {};
  const pairIndex: number[] = allEdges.map(({e}) => {
    const k = [e.from, e.to].sort().join('|');
    pairCount[k] = (pairCount[k] || 0) + 1;
    return pairCount[k] - 1;
  });

  const edgeEls = allEdges.map(({e, removed}, i) => {
    const a = geo[e.from];
    const b = geo[e.to];
    if (!a || !b) return null;
    const key = edgeKey(e);
    const pk = [e.from, e.to].sort().join('|');
    const n = pairCount[pk];
    // Offsets are measured on the pair's canonical direction, so A->B and B->A land on opposite sides.
    const [ca, cb] = e.from < e.to ? [a, b] : [b, a];
    const clen = Math.hypot(cb.cx - ca.cx, cb.cy - ca.cy) || 1;
    const perpX = -(cb.cy - ca.cy) / clen;
    const perpY = (cb.cx - ca.cx) / clen;
    const off = (pairIndex[i] - (n - 1) / 2) * fs * 1.5;
    let dx = b.cx - a.cx;
    let dy = b.cy - a.cy;
    const len = Math.hypot(dx, dy) || 1;
    dx /= len;
    dy /= len;
    const px = perpX * off;
    const py = perpY * off;
    const pad = fs * 0.3;
    const [x1, y1] = exitPoint({...a, cx: a.cx + px, cy: a.cy + py}, dx, dy, pad);
    const [x2, y2] = exitPoint({...b, cx: b.cx + px, cy: b.cy + py}, -dx, -dy, pad);
    const old = prevEdges.get(key);
    const isNew = !removed && (!old || (old.label || '') !== (e.label || ''));
    const start = isNew ? sched.edges[key] ?? 0.3 : -1;
    const prog = isNew
      ? interpolate(t, [start, start + sched.draw], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
          easing: Easing.inOut(Easing.cubic),
        })
      : 1;
    if (prog <= 0) return null;
    const color = isNew ? pal.accent : (pal as Record<string, string>)[e.type] || pal.ink;
    const opacity = removed ? fadeOut : 1;
    const ex = x1 + (x2 - x1) * prog;
    const ey = y1 + (y2 - y1) * prog;
    const arrowed = e.type !== 'board';
    const arrowOp = arrowed ? interpolate(prog, [0.8, 1], [0, 1], {extrapolateLeft: 'clamp'}) : 0;
    const labelOp = isNew
      ? interpolate(t, [start + sched.draw * 0.8, start + sched.draw + 0.25], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        })
      : 1;
    let line: React.ReactNode;
    const ax = ex - dx * fs * 0.45 * arrowOp;
    const ay = ey - dy * fs * 0.45 * arrowOp;
    if (e.type === 'control') {
      line = (
        <g>
          <line x1={x1} y1={y1} x2={ax} y2={ay} stroke={color} strokeWidth={fs * 0.38} />
          <line x1={x1} y1={y1} x2={ax} y2={ay} stroke={pal.background} strokeWidth={fs * 0.13} />
        </g>
      );
    } else if (e.type === 'board') {
      line = <line x1={x1} y1={y1} x2={ex} y2={ey} stroke={color} strokeWidth={fs * 0.11} strokeDasharray={`${fs * 0.55} ${fs * 0.35}`} />;
    } else if (e.type === 'money') {
      line = (
        <line x1={x1} y1={y1} x2={ax} y2={ay} stroke={color} strokeWidth={fs * 0.17} strokeLinecap="round" strokeDasharray={`0.01 ${fs * 0.42}`} />
      );
    } else {
      line = <line x1={x1} y1={y1} x2={ax} y2={ay} stroke={color} strokeWidth={fs * 0.12} />;
    }
    const side = n > 1 ? Math.sign(off) : 0;
    const mx = (x1 + x2) / 2 + perpX * side * fs * 0.85;
    const my = (y1 + y2) / 2 + perpY * side * fs * 0.85;
    const lfs = fs * 0.8;
    const lw = e.label ? textWidth(e.label, lfs) + lfs * 0.9 : 0;
    return (
      <g key={`${key}-${removed ? 'r' : 'c'}`} opacity={opacity}>
        {line}
        {arrowed ? <Arrow x={ex} y={ey} dx={dx} dy={dy} size={fs * 0.62} color={color} opacity={arrowOp} /> : null}
        {e.label ? (
          <g opacity={labelOp}>
            <rect x={mx - lw / 2} y={my - lfs * 0.95} width={lw} height={lfs * 1.6} rx={lfs * 0.3} fill={pal.background} opacity={0.94} />
            <text x={mx} y={my + lfs * 0.32} textAnchor="middle" fontSize={lfs} fontWeight={600} fill={color} fontFamily={family}>
              {e.label}
            </text>
          </g>
        ) : null}
      </g>
    );
  });

  const nodeIds = [...cur.show, ...removedNodes];
  const nodeEls = nodeIds.map((id) => {
    const n = nodesById[id];
    const g = geo[id];
    if (!n || !g) return null;
    const removed = !cur.show.includes(id);
    const isNew = !removed && !prevShow.has(id);
    const start = isNew ? sched.nodes[id] ?? 0.1 : -1;
    const p = isNew ? spring({frame: frame - Math.round(start * fps), fps, config: {damping: 14, mass: 0.6}}) : 1;
    if (isNew && frame < Math.round(start * fps)) return null;
    const hlOn = highlight.has(id);
    const pulse = hlOn
      ? 1 + 0.06 * Math.sin(Math.PI * clamp((t - (isNew ? start + 0.3 : sched.highlight)) / 0.6, 0, 1))
      : 1;
    const s = (0.82 + 0.18 * clamp(p, 0, 1.2)) * pulse;
    const opacity = removed ? fadeOut : clamp(p, 0, 1);
    const stroke = hlOn ? pal.accent : pal.ink;
    const sw = hlOn ? fs * 0.17 : fs * 0.09;
    return (
      <g key={id} opacity={opacity} transform={`translate(${g.cx} ${g.cy}) scale(${s}) translate(${-g.cx} ${-g.cy})`}>
        <NodeShape n={n} g={g} fs={fs} pal={pal} stroke={stroke} sw={sw} font={family} />
      </g>
    );
  });

  const types = [...new Set(cur.edges.map((e) => e.type))].filter((ty) => LEGEND[ty]);
  let lx = W * 0.05;
  const ly = H - fs * 1.6;
  const legend = (vertical ? [] : types).map((ty) => {
    const c = (pal as Record<string, string>)[ty] || pal.ink;
    const x0 = lx;
    const label = LEGEND[ty];
    lx += fs * 2.2 + textWidth(label, fs * 0.75) + fs * 1.4;
    const dash = ty === 'board' ? `${fs * 0.4} ${fs * 0.25}` : ty === 'money' ? `0.01 ${fs * 0.35}` : undefined;
    return (
      <g key={ty}>
        <line x1={x0} y1={ly} x2={x0 + fs * 1.8} y2={ly} stroke={c} strokeWidth={ty === 'control' ? fs * 0.3 : fs * 0.12} strokeDasharray={dash} strokeLinecap={ty === 'money' ? 'round' : undefined} />
        <text x={x0 + fs * 2.2} y={ly + fs * 0.27} fontSize={fs * 0.75} fill={pal.ink} opacity={0.75} fontFamily={family}>
          {label}
        </text>
      </g>
    );
  });

  const capOp = interpolate(t, [0, 0.3], [prev && prev.caption === cur.caption ? 1 : 0, 1], {extrapolateRight: 'clamp'});

  return (
    <AbsoluteFill style={{backgroundColor: pal.background}}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
        <g transform={`translate(${ox} ${oy}) scale(${scale}) translate(${-ox} ${-oy})`}>
          {edgeEls}
          {nodeEls}
        </g>
        {cur.caption ? (
          <text x={W * (vertical ? 0.06 : 0.05)} y={H * (vertical ? 0.14 : 0.075)} fontSize={fs * 1.35} fontWeight={700} fill={pal.ink} opacity={capOp} fontFamily={family}>
            {cur.caption}
          </text>
        ) : null}
        {legend}
      </svg>
    </AbsoluteFill>
  );
};
