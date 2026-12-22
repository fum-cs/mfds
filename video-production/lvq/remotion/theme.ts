export const W = 1920;
export const H = 1080;

export const PAPER = "#F6F2EA";
export const PANEL = "#FFFFFF";
export const INK = "#14171A";
export const DIM = "#3F4C51";
export const TEAL = "#2F5F6B";
export const CORAL = "#C0492F";
export const GOLD = "#B87A0A";
export const GRID = "#D9D3C6";
export const BLUE = "#2B6CB0";

export const SANS = '"DejaVu Sans", sans-serif';
export const MONO = '"DejaVu Sans Mono", monospace';

// Compact subtitle strip: ~30% shorter than the previous 130 px design, Yas stays at 44 px.
export const SUB_TRAY_TOP = 902;
export const SUB_STRIP_X = 40;
export const SUB_STRIP_Y = 926;
export const SUB_STRIP_W = 1840;
export const SUB_STRIP_H = 91;

export const TITLE_Y = 138;
export const SUBTITLE_Y = 176;
export const CONTENT_TOP = 212;
export const CONTENT_BOTTOM = 884;

export type SceneInfo = {
  id: string;
  start: number;
  end: number;
  from: number;
  to: number;
  slide: string[];
};
export type CueInfo = {
  id: string;
  scene: string;
  from: number;
  to: number;
  start: number;
  end: number;
  file: string;
  text: string;
};
export type Timing = {
  key: string;
  comp: string;
  filename: string;
  title_en: string;
  fps: number;
  totalSeconds: number;
  durationInFrames: number;
  scenes: SceneInfo[];
  cues: CueInfo[];
};
