import React from 'react';
import {AbsoluteFill, Img, interpolate, random, spring, staticFile, useCurrentFrame} from 'remotion';
import {DEFAULT_PALETTE, Frame, Palette, clamp} from './shared';

/**
 * LAYERED shot: a background plate plus cut-out layers (transparent PNGs), moved in the edit.
 * This is the cheap way to get motion: only images are generated; all movement is rendered here for 0 credits.
 *
 * Camera moves every layer by its depth (parallax): depth 0 = background plane, 1 = nearest the viewer.
 * Each layer can enter (slide, pop, fade), then keep a small idle loop (sway, bob, breathe) so nothing sits frozen.
 */
export type LayerSpec = {
  src: string; // file name inside the render's public folder
  depth?: number; // 0..1, default 0.5
  x?: number; // horizontal centre, 0..1 of frame width (default 0.5)
  y?: number; // bottom edge, 0..1 of frame height (default 1)
  h?: number; // layer height as a fraction of frame height (default 0.6)
  enter?: 'none' | 'left' | 'right' | 'bottom' | 'top' | 'pop' | 'fade';
  idle?: 'none' | 'sway' | 'bob' | 'breathe';
  delay?: number; // seconds before the entrance starts
  flip?: boolean; // mirror horizontally
};

export type LayeredProps = Frame & {
  background?: string; // file name inside the public folder; plain palette colour if missing
  layers: LayerSpec[];
  camera?: 'none' | 'push-in' | 'push-out' | 'pan-left' | 'pan-right' | 'drift' | 'shake';
  fx?: Array<'dust' | 'papers' | 'flicker' | 'vignette' | 'smoke'>;
  palette?: Partial<Palette>;
  pushAmount?: number; // push-in/out zoom fraction over the shot (default 0.08)
  seed?: string; // keeps particles identical between re-renders of the same shot
};

const ENTER_S = 0.6;

const cameraAt = (camera: LayeredProps['camera'], p: number, t: number, W: number, H: number, seed: string, amt = 0.08) => {
  // returns zoom and offset (px) for a layer at depth 1; scaled per layer by depth
  switch (camera) {
    case 'push-in':
      return {z: amt * p, dx: 0, dy: 0};
    case 'push-out':
      return {z: amt * (1 - p), dx: 0, dy: 0};
    case 'pan-left':
      return {z: 0.02, dx: W * 0.05 * (0.5 - p) * 2, dy: 0};
    case 'pan-right':
      return {z: 0.02, dx: -W * 0.05 * (0.5 - p) * 2, dy: 0};
    case 'drift':
      return {z: 0.03 * p, dx: Math.sin(t * 0.6) * W * 0.012, dy: Math.cos(t * 0.45) * H * 0.008};
    case 'shake': {
      const k = Math.floor(t * 24);
      return {z: 0.02, dx: (random(`${seed}sx${k}`) - 0.5) * W * 0.006, dy: (random(`${seed}sy${k}`) - 0.5) * H * 0.006};
    }
    default:
      return {z: 0, dx: 0, dy: 0};
  }
};

const Dust: React.FC<{t: number; W: number; H: number; seed: string; color: string}> = ({t, W, H, seed, color}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    {Array.from({length: 40}).map((_, i) => {
      const x0 = random(`${seed}dx${i}`) * W;
      const y0 = random(`${seed}dy${i}`) * H;
      const sp = 8 + random(`${seed}ds${i}`) * 22;
      const r = 1.5 + random(`${seed}dr${i}`) * 3.5;
      const y = (((y0 - t * sp) % H) + H) % H;
      const x = x0 + Math.sin(t * 0.7 + i) * 12;
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: r * 2, height: r * 2, borderRadius: r, background: color, opacity: 0.18 + random(`${seed}do${i}`) * 0.2}} />;
    })}
  </AbsoluteFill>
);

const Papers: React.FC<{t: number; W: number; H: number; seed: string; pal: Palette}> = ({t, W, H, seed, pal}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    {Array.from({length: 18}).map((_, i) => {
      const x0 = random(`${seed}px${i}`) * W;
      const start = random(`${seed}pt${i}`) * 2.5;
      const sp = H * (0.12 + random(`${seed}ps${i}`) * 0.12);
      const lt = t - start;
      if (lt < 0) return null;
      const y = -H * 0.1 + lt * sp;
      if (y > H * 1.1) return null;
      const x = x0 + Math.sin(lt * 1.8 + i) * W * 0.03;
      const rot = lt * (60 + random(`${seed}pr${i}`) * 120) * (i % 2 ? 1 : -1);
      const w = W * (0.025 + random(`${seed}pw${i}`) * 0.02);
      return (
        <div
          key={i}
          style={{position: 'absolute', left: x, top: y, width: w, height: w * 1.3, background: pal.background, border: `2px solid ${pal.ink}`, transform: `rotate(${rot}deg) rotateX(${Math.sin(lt * 3 + i) * 60}deg)`, opacity: 0.9}}
        />
      );
    })}
  </AbsoluteFill>
);

const Smoke: React.FC<{t: number; W: number; H: number; seed: string; color: string}> = ({t, W, H, seed, color}) => (
  <AbsoluteFill style={{pointerEvents: 'none'}}>
    {Array.from({length: 6}).map((_, i) => {
      const x0 = random(`${seed}smx${i}`) * W;
      const y0 = 0.3 * H + random(`${seed}smy${i}`) * 0.4 * H;
      const speed = 0.015 + random(`${seed}sms${i}`) * 0.01;
      const scale = 0.35 + random(`${seed}smsc${i}`) * 0.25;
      const phase = random(`${seed}smph${i}`) * Math.PI * 2;
      const x = x0 + Math.sin(t * 0.5 + phase) * W * 0.03;
      const y = (y0 - t * speed * H * 1.5) % (H * 1.3);
      const w = W * scale;
      const h = H * scale * 0.5;
      return (
        <div
          key={i}
          style={{
            position: 'absolute',
            left: x,
            top: y,
            width: w,
            height: h,
            borderRadius: '50%',
            background: `radial-gradient(ellipse at center, ${color}80 0%, ${color}00 70%)`,
            opacity: 0.04 + random(`${seed}smo${i}`) * 0.03,
            filter: 'blur(24px)',
            transform: `rotate(${Math.sin(t * 0.3 + i) * 8}deg)`,
          }}
        />
      );
    })}
  </AbsoluteFill>
);

export const Layered: React.FC<LayeredProps> = ({background, layers, camera = 'push-in', fx = [], palette, seed = 'shot', pushAmount, duration, fps, width: W, height: H}) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  const p = clamp(t / Math.max(duration, 0.1), 0, 1);
  const pal: Palette = {...DEFAULT_PALETTE, ...(palette || {})};
  const cam = cameraAt(camera, p, t, W, H, seed, pushAmount ?? 0.08);

  // background plane: depth 0 moves least; oversized so camera moves never show an edge
  const bgZ = 1.12 + cam.z * 0.4;
  const bg = (
    <AbsoluteFill style={{transform: `translate(${cam.dx * 0.3}px, ${cam.dy * 0.3}px) scale(${bgZ})`}}>
      {background ? <Img src={staticFile(background)} style={{width: '100%', height: '100%', objectFit: 'cover'}} /> : <AbsoluteFill style={{background: pal.background}} />}
    </AbsoluteFill>
  );

  const layerEls = layers.map((L, i) => {
    const depth = clamp(L.depth ?? 0.5, 0, 1);
    const k = 0.4 + depth; // parallax factor
    const z = 1 + cam.z * k;
    const hPx = H * (L.h ?? 0.6);
    const cx = W * (L.x ?? 0.5);
    const bottom = H * (L.y ?? 1);
    const local = t - (L.delay ?? 0);
    const f = Math.round(local * fps);
    const sp = spring({frame: f, fps, config: {damping: 15, mass: 0.6}, durationInFrames: Math.round(ENTER_S * fps)});
    const e = clamp(sp, 0, 1.2);
    let ex = 0, ey = 0, es = 1, eo = 1;
    switch (L.enter) {
      case 'left': ex = -(1 - e) * W * 0.7; break;
      case 'right': ex = (1 - e) * W * 0.7; break;
      case 'bottom': ey = (1 - e) * H * 0.6; break;
      case 'top': ey = -(1 - e) * H * 0.6; break;
      case 'pop': es = Math.max(0, e); break;
      case 'fade': eo = clamp(interpolate(local, [0, ENTER_S], [0, 1]), 0, 1); break;
    }
    if (L.enter && L.enter !== 'none' && local < 0) eo = 0;
    let rot = 0, iy = 0, isy = 1;
    const ph = i * 1.7;
    switch (L.idle) {
      case 'sway': rot = Math.sin(t * 2.1 + ph) * 1.4; break;
      case 'bob': iy = Math.sin(t * 3.1 + ph) * H * 0.006; break;
      case 'breathe': isy = 1 + Math.sin(t * 2.4 + ph) * 0.012; break;
    }
    return (
      <div
        key={i}
        style={{
          position: 'absolute',
          left: cx,
          top: bottom,
          height: hPx,
          transform: `translate(-50%, -100%) translate(${cam.dx * k + ex}px, ${cam.dy * k + ey + iy}px) scale(${z * es}) rotate(${rot}deg) scaleY(${isy}) ${L.flip ? 'scaleX(-1)' : ''}`,
          transformOrigin: '50% 100%',
          opacity: eo,
        }}
      >
        <Img src={staticFile(L.src)} style={{height: '100%', width: 'auto', display: 'block'}} />
      </div>
    );
  });

  // flicker: brief dips in light, deterministic per shot
  const fk = Math.floor(t * 12);
  const flick = fx.includes('flicker') ? (random(`${seed}f${fk}`) > 0.82 ? 0.12 + random(`${seed}g${fk}`) * 0.1 : 0.02) : 0;

  return (
    <AbsoluteFill style={{backgroundColor: pal.background, overflow: 'hidden'}}>
      {bg}
      {/* nearer layers drawn last */}
      {layerEls
        .map((el, i) => ({el, d: layers[i].depth ?? 0.5}))
        .sort((a, b) => a.d - b.d)
        .map((o) => o.el)}
      {fx.includes('dust') ? <Dust t={t} W={W} H={H} seed={seed} color={pal.background} /> : null}
      {fx.includes('papers') ? <Papers t={t} W={W} H={H} seed={seed} pal={pal} /> : null}
      {fx.includes('smoke') ? <Smoke t={t} W={W} H={H} seed={seed} color={pal.ink} /> : null}
      {flick ? <AbsoluteFill style={{background: '#000', opacity: flick}} /> : null}
      {fx.includes('vignette') ? <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} /> : null}
    </AbsoluteFill>
  );
};