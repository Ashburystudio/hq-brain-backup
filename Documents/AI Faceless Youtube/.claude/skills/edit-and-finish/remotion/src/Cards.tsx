import React from 'react';
import {AbsoluteFill, interpolate, spring, useCurrentFrame} from 'remotion';
import {DEFAULT_PALETTE, Frame, Palette, clamp, isNumberToken, useBibleFont} from './shared';

/** Seconds from the start of the shot when each word lands. Written by render_motion.py (also the sound cue). */
export type CardSchedule = {words: number[]};

export type TextCardProps = Frame & {
  text: string;
  kicker?: string;
  palette?: Partial<Palette>;
  font?: string;
  schedule?: CardSchedule;
  push?: number;
};

export type QuoteCardProps = Frame & {
  quote: string;
  speaker?: string;
  source?: string;
  palette?: Partial<Palette>;
  font?: string;
  schedule?: CardSchedule;
  push?: number;
};

const wordStyle = (frame: number, fps: number, start: number) => {
  const p = spring({frame: frame - Math.round(start * fps), fps, config: {damping: 16, mass: 0.5}});
  return {opacity: clamp(p, 0, 1), transform: `translateY(${(1 - clamp(p, 0, 1)) * 0.35}em)`};
};

export const TextCard: React.FC<TextCardProps> = ({text, kicker, palette, font, schedule, push = 0.03, duration, fps, width: W, height: H}) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  const family = useBibleFont(font);
  const pal: Palette = {...DEFAULT_PALETTE, ...(palette || {})};
  const words = text.split(/\s+/).filter(Boolean);
  const base = Math.min(W, H) * (text.length > 40 ? 0.062 : text.length > 22 ? 0.075 : 0.092);
  const starts = schedule?.words || words.map((_, i) => 0.12 + i * 0.07);
  const scale = 1 + push * clamp(t / Math.max(duration, 0.1), 0, 1);
  const kOp = interpolate(t, [0, 0.25], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: pal.background, justifyContent: 'center', alignItems: 'center', fontFamily: family}}>
      <div style={{transform: `scale(${scale})`, width: '80%', textAlign: 'center'}}>
        {kicker ? (
          <div style={{color: pal.accent, fontSize: base * 0.32, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase', marginBottom: base * 0.35, opacity: kOp}}>
            {kicker}
          </div>
        ) : null}
        <div style={{color: pal.ink, fontSize: base, fontWeight: 700, lineHeight: 1.12}}>
          {words.map((w, i) => (
            <span key={i} style={{display: 'inline-block', marginRight: '0.28em', color: isNumberToken(w) ? pal.accent : pal.ink, ...wordStyle(frame, fps, starts[i] ?? 0)}}>
              {w}
            </span>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const QuoteCard: React.FC<QuoteCardProps> = ({quote, speaker, source, palette, font, schedule, push = 0.025, duration, fps, width: W, height: H}) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  const family = useBibleFont(font);
  const pal: Palette = {...DEFAULT_PALETTE, ...(palette || {})};
  const words = quote.split(/\s+/).filter(Boolean);
  const base = Math.min(W, H) * (quote.length > 120 ? 0.045 : quote.length > 60 ? 0.055 : 0.068);
  const starts = schedule?.words || words.map((_, i) => 0.3 + i * 0.12);
  const last = starts.length ? starts[starts.length - 1] : 0.3;
  const scale = 1 + push * clamp(t / Math.max(duration, 0.1), 0, 1);
  const markOp = interpolate(t, [0, 0.3], [0, 1], {extrapolateRight: 'clamp'});
  const tailOp = interpolate(t, [last + 0.2, last + 0.6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: pal.background, justifyContent: 'center', alignItems: 'center', fontFamily: family}}>
      <div style={{transform: `scale(${scale})`, width: '74%'}}>
        <div style={{color: pal.accent, fontSize: base * 2.6, fontWeight: 700, lineHeight: 0.7, height: base * 1.1, opacity: markOp}}>“</div>
        <div style={{color: pal.ink, fontSize: base, fontWeight: 600, lineHeight: 1.25}}>
          {words.map((w, i) => (
            <span key={i} style={{display: 'inline-block', marginRight: '0.26em', ...wordStyle(frame, fps, starts[i] ?? 0)}}>
              {w}
            </span>
          ))}
        </div>
        {speaker ? (
          <div style={{color: pal.ink, fontSize: base * 0.55, fontWeight: 700, marginTop: base * 0.7, opacity: tailOp}}>— {speaker}</div>
        ) : null}
        {source ? (
          <div style={{color: pal.ink, fontSize: base * 0.38, marginTop: base * 0.25, opacity: tailOp * 0.7, letterSpacing: '0.04em'}}>Source: {source}</div>
        ) : null}
      </div>
    </AbsoluteFill>
  );
};
