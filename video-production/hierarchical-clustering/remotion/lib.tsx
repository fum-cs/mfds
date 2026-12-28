import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import {
  W, H, PAPER, PANEL, INK, DIM, TEAL, CORAL, GOLD, GRID, SANS, MONO,
  SUB_TRAY_TOP, SUB_STRIP_X, SUB_STRIP_Y, SUB_STRIP_W, SUB_STRIP_H,
} from "./theme";

/* ------------------------------------------------------------ math helpers */
export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOut = (t: number) => 1 - Math.pow(1 - clamp01(t), 3);
export const easeIn = (t: number) => Math.pow(clamp01(t), 3);
export const easeInOut = (t: number) => {
  const x = clamp01(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const smooth = (t: number) => {
  const x = clamp01(t);
  return x * x * (3 - 2 * x);
};
/** progress of local time between a and b */
export const P = (t: number, a: number, b: number, ease: (x: number) => number = smooth) =>
  ease(clamp01((t - a) / Math.max(b - a, 1e-6)));

/* ------------------------------------------------------------ colour helpers */
const hexToRgb = (hex: string): [number, number, number] => {
  const h = hex.replace("#", "");
  return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
};
export const mixHex = (a: string, b: string, t: number) => {
  const ca = hexToRgb(a), cb = hexToRgb(b);
  const k = clamp01(t);
  return `rgb(${Math.round(lerp(ca[0], cb[0], k))},${Math.round(lerp(ca[1], cb[1], k))},${Math.round(lerp(ca[2], cb[2], k))})`;
};
export const chainColor = (i: number, n: number) => mixHex(TEAL, CORAL, n <= 1 ? 0 : i / (n - 1));
export const rgbCss = (v: number[]) =>
  `rgb(${Math.round(clamp01(v[0]) * 255)},${Math.round(clamp01(v[1]) * 255)},${Math.round(clamp01(v[2]) * 255)})`;

/* ------------------------------------------------------------ plot mapping */
export type Box = { x: number; y: number; w: number; h: number };
export type Domain = { xmin: number; xmax: number; ymin: number; ymax: number };
export type Plot = {
  box: Box; dom: Domain; s: number; pw: number; ph: number; ox: number; oy: number;
  X: (x: number) => number; Y: (y: number) => number;
};
export const makePlot = (box: Box, dom: Domain): Plot => {
  const s = Math.min(box.w / (dom.xmax - dom.xmin), box.h / (dom.ymax - dom.ymin));
  const pw = (dom.xmax - dom.xmin) * s;
  const ph = (dom.ymax - dom.ymin) * s;
  const ox = box.x + (box.w - pw) / 2;
  const oy = box.y + (box.h - ph) / 2;
  return {
    box, dom, s, pw, ph, ox, oy,
    X: (x: number) => ox + (x - dom.xmin) * s,
    Y: (y: number) => oy + ph - (y - dom.ymin) * s,
  };
};

export const PlotPanel: React.FC<{
  plot: Plot; labels?: boolean; axisNames?: [string, string]; opacity?: number;
}> = ({ plot, labels = true, axisNames = ["x₁", "x₂"], opacity = 1 }) => {
  const { ox, oy, pw, ph, dom, X, Y } = plot;
  const xs: number[] = [];
  const ys: number[] = [];
  for (let v = Math.ceil(dom.xmin); v <= Math.floor(dom.xmax); v++) xs.push(v);
  for (let v = Math.ceil(dom.ymin); v <= Math.floor(dom.ymax); v++) ys.push(v);
  return (
    <g opacity={opacity}>
      <rect x={ox} y={oy} width={pw} height={ph} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.12} strokeWidth={1.4} />
      {xs.filter((v) => v % 2 === 0).map((v) => (
        <line key={`gx${v}`} x1={X(v)} y1={oy} x2={X(v)} y2={oy + ph} stroke={GRID} strokeWidth={1} />
      ))}
      {ys.filter((v) => v % 2 === 0).map((v) => (
        <line key={`gy${v}`} x1={ox} y1={Y(v)} x2={ox + pw} y2={Y(v)} stroke={GRID} strokeWidth={1} />
      ))}
      {dom.xmin <= 0 && dom.xmax >= 0 ? (
        <line x1={X(0)} y1={oy} x2={X(0)} y2={oy + ph} stroke={INK} strokeOpacity={0.3} strokeWidth={1.4} />
      ) : null}
      {dom.ymin <= 0 && dom.ymax >= 0 ? (
        <line x1={ox} y1={Y(0)} x2={ox + pw} y2={Y(0)} stroke={INK} strokeOpacity={0.3} strokeWidth={1.4} />
      ) : null}
      {labels ? (
        <g fontFamily={SANS} fontSize={20} fill={DIM}>
          {xs.filter((v) => v % 2 === 0).map((v) => (
            <text key={`tx${v}`} x={X(v)} y={oy + ph + 24} textAnchor="middle" fontFamily={MONO} fontSize={17} opacity={0.78}>{v}</text>
          ))}
          {ys.filter((v) => v % 2 === 0).map((v) => (
            <text key={`ty${v}`} x={ox - 12} y={Y(v) + 5} textAnchor="end" fontFamily={MONO} fontSize={17} opacity={0.78}>{v}</text>
          ))}
          <text x={ox + pw + 12} y={Y(0) + 7} fill={DIM}>{axisNames[0]}</text>
          <text x={X(0) + 10} y={oy - 8} fill={DIM}>{axisNames[1]}</text>
        </g>
      ) : null}
    </g>
  );
};

/* ------------------------------------------------------------ equation images */
const EQ_RATIO: Record<string, number> = {
  bmu_1: 19.33 / 9.40, bmu_2: 97.86 / 14.05,
  update_1: 79.15 / 9.96, update_2: 107.32 / 9.96,
  update_3: 174.77 / 10.32, update_4: 239.31 / 10.32,
  hard_update: 143.89 / 27.26,
  gaussian_h: 119.38 / 24.44,
  hard_sched: 112.58 / 50.68,
  gauss_sched: 135.75 / 47.43,
  v_data: 232.83 / 9.96,
  mesh_update: 114.52 / 10.39,
  rgb: 167.50 / 11.23,
  code_bmu: 94.69 / 15.09,
  code_update_hard: 161.82 / 10.39,
  code_update_gauss: 230.34 / 13.35,
  code_sched_hard: 206.26 / 23.90,
  code_sched_gauss: 281.78 / 19.92,
  code_h: 134.75 / 24.44,
  code_reshape: 134.87 / 9.96,
};
export const Eq: React.FC<{
  name: string; x: number; y: number; height: number;
  anchor?: "left" | "middle" | "right"; opacity?: number;
}> = ({ name, x, y, height, anchor = "middle", opacity = 1 }) => {
  const ratio = EQ_RATIO[name] ?? 8;
  const w = height * ratio;
  const left = anchor === "middle" ? x - w / 2 : anchor === "right" ? x - w : x;
  return (
    <image href={staticFile(`eq/${name}.svg`)} x={left} y={y} width={w} height={height} opacity={opacity} />
  );
};

/* ------------------------------------------------------------ code panel */
export type CodeLine = { text: string; dim?: boolean };
export const CodeView: React.FC<{
  x: number; y: number; w: number; lines: CodeLine[];
  active?: number[]; fontSize?: number; lineHeight?: number; title?: string;
  opacity?: number;
}> = ({ x, y, w, lines, active = [], fontSize = 24, lineHeight = 40, title, opacity = 1 }) => {
  const pad = 24;
  const h = lines.length * lineHeight + pad * 2 + (title ? 26 : 0);
  return (
    <g opacity={opacity}>
      <rect x={x} y={y} width={w} height={h} rx={12} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
      {title ? (
        <text x={x + pad} y={y + 26} fontFamily={MONO} fontSize={16} fill={TEAL} letterSpacing={1.2}>{title}</text>
      ) : null}
      {lines.map((ln, i) => {
        const ly = y + pad + (title ? 28 : 0) + i * lineHeight;
        const isActive = active.includes(i);
        const isAnyActive = active.length > 0;
        return (
          <g key={i}>
            {isActive ? (
              <rect x={x + 10} y={ly - 2} width={w - 20} height={lineHeight - 2} rx={6} fill={CORAL} fillOpacity={0.13} />
            ) : null}
            {isActive ? (
              <rect x={x + 10} y={ly - 2} width={6} height={lineHeight - 2} rx={2} fill={CORAL} />
            ) : null}
            <text
              x={x + pad + 10} y={ly + lineHeight * 0.68}
              fontFamily={MONO} fontSize={fontSize}
              fill={ln.dim ? DIM : INK}
              opacity={isAnyActive && !isActive ? 0.55 : 1}
              xmlSpace="preserve"
            >{ln.text}</text>
          </g>
        );
      })}
    </g>
  );
};

/* ------------------------------------------------------------ chips / labels */
export const Chip: React.FC<{
  x: number; y: number; text: string; color?: string; opacity?: number; fontSize?: number;
  anchor?: "start" | "middle" | "end";
}> = ({ x, y, text, color = INK, opacity = 1, fontSize = 26, anchor = "middle" }) => {
  const w = text.length * fontSize * 0.57 + 30;
  const left = anchor === "middle" ? x - w / 2 : anchor === "end" ? x - w : x;
  return (
    <g opacity={opacity}>
      <rect x={left} y={y - fontSize - 6} width={w} height={fontSize + 18} rx={10} fill={PANEL} fillOpacity={0.92} stroke={color} strokeOpacity={0.35} strokeWidth={1.4} />
      <text x={left + 15} y={y + 3} fontFamily={SANS} fontSize={fontSize} fill={color}>{text}</text>
    </g>
  );
};

export const Label: React.FC<{
  x: number; y: number; text: string; size?: number; color?: string; weight?: number;
  anchor?: "start" | "middle" | "end"; opacity?: number; mono?: boolean;
}> = ({ x, y, text, size = 26, color = DIM, weight = 400, anchor = "middle", opacity = 1, mono = false }) => (
  <text x={x} y={y} fontFamily={mono ? MONO : SANS} fontSize={size} fill={color}
    fontWeight={weight} textAnchor={anchor} opacity={opacity}>{text}</text>
);

/* ------------------------------------------------------------ global chrome */
export const BoardGrid: React.FC = () => (
  <g opacity={0.5}>
    {Array.from({ length: Math.ceil(W / 48) + 1 }).map((_, i) => (
      <line key={`v${i}`} x1={i * 48} y1={0} x2={i * 48} y2={SUB_TRAY_TOP} stroke={TEAL} strokeOpacity={0.045} strokeWidth={1} />
    ))}
    {Array.from({ length: Math.ceil(H / 48) + 1 }).map((_, i) => (
      <line key={`h${i}`} x1={0} y1={i * 48} x2={W} y2={i * 48} stroke={TEAL} strokeOpacity={0.045} strokeWidth={1} />
    ))}
  </g>
);

export const Branding: React.FC = () => (
  <g>
    <image href={staticFile("fum-logo.png")} x={28} y={34} width={74} height={96} />
    <text x={118} y={76} fontFamily={SANS} fontSize={21} fontWeight={700} fill={INK}>Ferdowsi University of Mashhad</text>
    <text x={118} y={103} fontFamily={SANS} fontSize={17} fill={TEAL}>Department of Computer Science</text>
    <text x={118} y={127} fontFamily={SANS} fontSize={17} fill={TEAL}>Mahmood Amintoosi</text>
  </g>
);

/* ------------------------------------------------------------ data helpers */
export type Snap = { t: number; epoch: number; eps: number; r: number; M: number[][]; alpha?: number; sigma?: number };
export const snapAt = (snaps: Snap[], p: number) => {
  const n = snaps.length;
  const f = clamp01(p) * (n - 1);
  const i = Math.min(n - 2, Math.floor(f));
  const k = f - i;
  const a = snaps[i], b = snaps[Math.min(n - 1, i + 1)];
  const M = a.M.map((row, ri) => row.map((v, ci) => lerp(v, b.M[ri][ci], k)));
  return {
    M,
    epoch: k < 0.5 ? a.epoch : b.epoch,
    t: Math.round(lerp(a.t, b.t, k)),
    eps: lerp(a.eps, b.eps, k),
    r: lerp(a.r, b.r, k),
    alpha: lerp(a.alpha ?? a.eps, b.alpha ?? b.eps, k),
    sigma: lerp(a.sigma ?? a.r, b.sigma ?? b.r, k),
  };
};

export const Grid12: React.FC<{
  M: number[]; x: number; y: number; cell: number; Q?: number;
  opacity?: number; stroke?: string; highlight?: number | null; highlightOpacity?: number;
  neighbors?: number[]; dimOthers?: boolean;
}> = ({ M, x, y, cell, Q = 12, opacity = 1, stroke = "#00000022", highlight = null,
  highlightOpacity = 0, neighbors = [], dimOthers = false }) => {
  const size = cell * Q;
  return (
    <g opacity={opacity}>
      <clipPath id={`gclip-${x}-${y}-${cell}`}>
        <rect x={x} y={y} width={size} height={size} />
      </clipPath>
      <g clipPath={`url(#gclip-${x}-${y}-${cell})`}>
        {Array.from({ length: Q * Q }).map((_, idx) => {
          const r = Math.floor(idx / Q), c = idx % Q;
          const rgb = M[idx] ?? [1, 1, 1];
          const isH = highlight === idx;
          const isN = neighbors.includes(idx);
          const cx = x + c * cell;
          const cy = y + size - (r + 1) * cell;
          return (
            <g key={idx}>
              <rect x={cx} y={cy} width={cell} height={cell} fill={rgbCss(rgb)}
                opacity={dimOthers && !isH && !isN ? 0.45 : 1}
                stroke={isH ? "#FFFFFF" : isN ? "#FFFFFF" : stroke}
                strokeWidth={isH ? Math.max(2.5, cell * 0.075) : isN ? Math.max(1.4, cell * 0.045) : 0.6} />
              {isH && highlightOpacity > 0 ? (
                <rect x={cx - 2} y={cy - 2} width={cell + 4} height={cell + 4} fill="none"
                  stroke={CORAL} strokeWidth={Math.max(3, cell * 0.09)} opacity={highlightOpacity} rx={2} />
              ) : null}
            </g>
          );
        })}
        {highlight !== null && highlightOpacity > 0 ? (() => {
          const r0 = Math.floor(highlight / Q), c0 = highlight % Q;
          const ccx = x + (c0 + 0.5) * cell;
          const ccy = y + size - (r0 + 0.5) * cell;
          return (
            <g opacity={highlightOpacity}>
              <circle cx={ccx} cy={ccy} r={cell * 0.34} fill="none" stroke={CORAL} strokeWidth={Math.max(2.5, cell * 0.08)} />
            </g>
          );
        })() : null}
      </g>
      <rect x={x} y={y} width={size} height={size} fill="none" stroke={INK} strokeOpacity={0.35} strokeWidth={1.4} />
    </g>
  );
};

/* ------------------------------------------------------------ static chrome shell */
export const Canvas: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill style={{ backgroundColor: PAPER }}>
    <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0 }}>
      <BoardGrid />
      {children}
    </svg>
  </AbsoluteFill>
);

export const SubtitleStrip: React.FC<{ file: string; opacity: number }> = ({ file, opacity }) => (
  <Img src={staticFile(file)} style={{
    position: "absolute", left: SUB_STRIP_X, top: SUB_STRIP_Y,
    width: SUB_STRIP_W, height: SUB_STRIP_H, opacity,
  }} />
);

export const SubTray: React.FC = () => (
  <g>
    <rect x={0} y={SUB_TRAY_TOP} width={W} height={H - SUB_TRAY_TOP} fill={PAPER} fillOpacity={0.96} />
    <line x1={0} y1={SUB_TRAY_TOP} x2={W} y2={SUB_TRAY_TOP} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
  </g>
);
