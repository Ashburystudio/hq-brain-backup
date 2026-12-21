import {useEffect, useState} from 'react';
import {cancelRender, continueRender, delayRender, staticFile} from 'remotion';

export type Palette = {
  background: string;
  ink: string;
  accent: string;
  muted?: string;
  ownership?: string;
  board?: string;
  money?: string;
  control?: string;
};

export type Frame = {
  duration: number; // seconds
  fps: number;
  width: number;
  height: number;
};

export const DEFAULT_PALETTE: Palette = {
  background: '#F4EFE6',
  ink: '#1E1E24',
  accent: '#E4572E',
  muted: '#B8B2A7',
  ownership: '#1E1E24',
  board: '#3A6EA5',
  money: '#2E8B57',
  control: '#8E44AD',
};

const FALLBACK = 'Inter, "Helvetica Neue", Helvetica, Arial, sans-serif';

/**
 * Loads the bible font from the render's public folder (font file name relative to it).
 * A missing or broken font stops the render: a card in the wrong font must never ship silently.
 */
export const useBibleFont = (file?: string): string => {
  const [handle] = useState(() => (file ? delayRender(`font ${file}`) : null));
  useEffect(() => {
    if (!file || handle === null) return;
    const face = new FontFace('BibleFont', `url("${staticFile(file)}")`);
    face
      .load()
      .then((f) => {
        document.fonts.add(f);
        continueRender(handle);
      })
      .catch((e) => cancelRender(new Error(`Font "${file}" could not be loaded: ${e}`)));
  }, [file, handle]);
  return file ? `BibleFont, ${FALLBACK}` : FALLBACK;
};

/** Rough text width for layout (no DOM measuring during render). */
export const textWidth = (text: string, fontSize: number, factor = 0.56): number =>
  [...text].length * fontSize * factor;

export const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

export const isNumberToken = (w: string) => /[0-9]/.test(w) || /^[$€£¥%]/.test(w);
