import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {DEFAULT_PALETTE, Frame, Palette, useBibleFont} from './shared';

export type Word = {text: string; start: number; end: number};

/** A piece of the Short: a clip (public folder, starting at its own 0) shown from..to seconds of the Short.
 *  fit "stack" = 16:9 footage over a blurred fill; "full" = already 9:16 (vertical map or card), fills the frame. */
export type Segment = {video: string; from: number; to: number; fit: 'stack' | 'full' | 'crop'};

export type ShortFrameProps = Frame & {
  video?: string; // single clip for the whole Short (alternative to segments)
  segments?: Segment[];
  words: Word[]; // seconds from the start of the Short (Whisper timing, script spelling)
  hook?: string; // on-screen hook line, top safe zone
  hookUntil?: number; // seconds the hook stays up
  mode?: 'stack' | 'crop';
  focus?: number; // crop mode: horizontal focus 0..1
  palette?: Partial<Palette>;
  font?: string;
  captionColor?: string;
};

// Safe box shared by Shorts, Reels and TikTok (top 10%, bottom 22%, left 5%, right 14%).
export const safeBox = (W: number, H: number) => ({x0: W * 0.05, x1: W * 0.86, y0: H * 0.1, y1: H * 0.78});

type Chunk = {words: Word[]; start: number; end: number};

export const chunkWords = (words: Word[], maxWords = 3, maxChars = 16): Chunk[] => {
  const chunks: Chunk[] = [];
  let cur: Word[] = [];
  const flush = () => {
    if (cur.length) chunks.push({words: cur, start: cur[0].start, end: cur[cur.length - 1].end});
    cur = [];
  };
  words.forEach((w, i) => {
    const chars = cur.map((x) => x.text).join(' ').length + w.text.length + 1;
    if (cur.length && (cur.length >= maxWords || chars > maxChars || w.start - cur[cur.length - 1].end > 0.35)) flush();
    cur.push(w);
    if (/[.!?,;:—]$/.test(w.text) || i === words.length - 1) flush();
  });
  // each chunk stays up until the next one starts (no flicker between chunks)
  chunks.forEach((c, i) => {
    const next = chunks[i + 1];
    c.end = next ? Math.max(c.end, Math.min(next.start, c.end + 0.6)) : c.end + 0.3;
  });
  return chunks;
};

const Picture: React.FC<{src: string; fit: Segment['fit']; focus: number; W: number}> = ({src, fit, focus, W}) => {
  const fgH = (W * 9) / 16;
  const H = (W * 16) / 9;
  if (fit === 'full') return <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
  if (fit === 'crop')
    return <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${focus * 100}% 50%`}} />;
  return (
    <>
      <AbsoluteFill style={{filter: 'blur(40px) brightness(0.5)', transform: 'scale(1.15)'}}>
        <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      <div style={{position: 'absolute', left: 0, top: H * 0.4 - fgH / 2, width: W, height: fgH}}>
        <OffthreadVideo src={src} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </div>
    </>
  );
};

export const ShortFrame: React.FC<ShortFrameProps> = ({
  video,
  segments,
  duration,
  words,
  hook,
  hookUntil = 2.5,
  mode = 'stack',
  focus = 0.5,
  palette,
  font,
  captionColor = '#FFFFFF',
  fps,
  width: W,
  height: H,
}) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  const family = useBibleFont(font);
  const pal: Palette = {...DEFAULT_PALETTE, ...(palette || {})};
  const box = safeBox(W, H);
  const segNow = (segments || []).find((sg) => t >= sg.from && t < sg.to);
  const fitNow = segNow ? segNow.fit : mode;
  const chunks = chunkWords(words);
  const chunk = chunks.find((c) => t >= c.start && t < c.end);
  const fsCap = W * 0.064;
  const fsHook = W * 0.072;
  const hookOp = hook ? interpolate(t, [hookUntil - 0.25, hookUntil], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}) : 0;
  const fgH = (W * 9) / 16;

  return (
    <AbsoluteFill style={{backgroundColor: '#000', fontFamily: family}}>
      {(segments && segments.length ? segments : [{video: video || '', from: 0, to: duration, fit: mode}]).map((sg, i) => (
        <Sequence key={i} from={Math.round(sg.from * fps)} durationInFrames={Math.max(1, Math.round((sg.to - sg.from) * fps))}>
          <Picture src={staticFile(sg.video)} fit={sg.fit} focus={focus} W={W} />
        </Sequence>
      ))}

      {hook && hookOp > 0 ? (
        <div
          style={{
            position: 'absolute',
            left: box.x0,
            width: box.x1 - box.x0,
            top: box.y0 + H * 0.02,
            textAlign: 'center',
            color: pal.background,
            fontSize: fsHook,
            fontWeight: 800,
            lineHeight: 1.1,
            opacity: hookOp,
          }}
        >
          <span style={{backgroundColor: pal.accent, padding: '0.12em 0.35em', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{hook}</span>
        </div>
      ) : null}

      {chunk ? (
        <div
          style={{
            position: 'absolute',
            left: box.x0,
            width: box.x1 - box.x0,
            // stacked: under the 16:9 picture; full-frame (vertical map/card) or crop: the caption band 0.66-0.78
            top: fitNow === 'stack' ? H * 0.4 + fgH / 2 + H * 0.05 : H * 0.67,
            textAlign: 'center',
            fontSize: fsCap,
            fontWeight: 800,
            lineHeight: 1.15,
          }}
        >
          {chunk.words.map((w, i) => {
            const active = t >= w.start && t < (chunk.words[i + 1]?.start ?? chunk.end);
            return (
              <span
                key={i}
                style={{
                  color: active ? pal.accent : captionColor,
                  WebkitTextStroke: `${fsCap * 0.14}px #000`,
                  paintOrder: 'stroke fill',
                  marginRight: '0.25em',
                  display: 'inline-block',
                }}
              >
                {w.text}
              </span>
            );
          })}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
