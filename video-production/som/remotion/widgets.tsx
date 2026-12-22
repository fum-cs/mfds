import React from "react";
import { INK, DIM, TEAL, CORAL, PANEL, SANS, MONO, GOLD, BLUE } from "./theme";
import { clamp01, chainColor, rgbCss, Plot, Grid12 } from "./lib";

/* ---------------- V data cloud and 1-D chain in feature space ---------------- */
export const VCloud: React.FC<{ plot: Plot; X: number[][]; opacity?: number; n?: number }> = ({ plot, X, opacity = 0.5, n }) => (
  <g>
    {X.slice(0, n ?? X.length).map((pt, i) => (
      <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4.2} fill={TEAL} opacity={opacity} />
    ))}
  </g>
);

export const VChain: React.FC<{
  plot: Plot; M: number[][]; r?: number; ring?: number | null; ringColor?: string;
  selected?: number[]; selectedColor?: string; pulse?: number; colorAt?: (i: number) => string;
  lineOpacity?: number; nodeOpacity?: number;
}> = ({ plot, M, r = 7, ring = null, ringColor = CORAL, selected = [], selectedColor = "#7FA9B0",
  pulse = 0, colorAt, lineOpacity = 0.75, nodeOpacity = 1 }) => (
  <g>
    {M.map((p, i) => i < M.length - 1 ? (
      <line key={i} x1={plot.X(p[0])} y1={plot.Y(p[1])} x2={plot.X(M[i + 1][0])} y2={plot.Y(M[i + 1][1])}
        stroke="#8C3B26" strokeWidth={2.4} opacity={lineOpacity} />
    ) : null)}
    {M.map((p, i) => {
      const isR = ring === i;
      const isS = selected.includes(i);
      return (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])}
          r={isR ? r + 3 + pulse : isS ? r + 2 : r}
          fill={isR ? ringColor : isS ? selectedColor : colorAt ? (colorAt(i) || chainColor(i, M.length)) : chainColor(i, M.length)}
          stroke={INK} strokeWidth={1.5} opacity={nodeOpacity} />
      );
    })}
  </g>
);

/* ---------------- 2-D mesh in feature space ---------------- */
export const MeshPlot: React.FC<{
  plot: Plot; M: number[][]; node: number[][]; q?: number;
  colorAt?: (i: number) => string; edgeColor?: string; edgeWidth?: number; edgeOpacity?: number;
  r?: number; ring?: number | null; ringColor?: string; selected?: number[]; selectedColor?: string; pulse?: number;
  nodeOpacity?: number; lineOpacity?: number; opacity?: number;
}> = ({ plot, M, node, q = 5, colorAt, edgeColor = "#8C3B26", edgeWidth = 2.2, edgeOpacity = 0.8,
  r = 6, ring = null, ringColor = CORAL, selected = [], selectedColor = GOLD, pulse = 0, nodeOpacity = 1, lineOpacity = 1, opacity = 1 }) => {
  const edges: [number, number][] = [];
  for (let i = 0; i < q; i++) {
    for (let j = 0; j < q; j++) {
      const k = i * q + j;
      if (i + 1 < q) edges.push([k, k + q]);
      if (j + 1 < q) edges.push([k, k + 1]);
    }
  }
  return (
    <g opacity={opacity}>
      {edges.map(([a, b], idx) => (
        <line key={idx} x1={plot.X(M[a][0])} y1={plot.Y(M[a][1])}
          x2={plot.X(M[b][0])} y2={plot.Y(M[b][1])}
          stroke={edgeColor} strokeWidth={edgeWidth} opacity={edgeOpacity * lineOpacity} />
      ))}
      {M.map((p, i) => {
        const isR = ring === i;
        const isS = selected.includes(i);
        return (
          <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])}
            r={isR ? r + 3 + pulse : isS ? r + 2 : r}
            fill={isR ? ringColor : isS ? selectedColor : colorAt ? colorAt(i) : CORAL}
            stroke={INK} strokeWidth={1.4} opacity={nodeOpacity} />
        );
      })}
    </g>
  );
};

/* ---------------- 5x5 map-space grid with Gaussian or hard weights ---------------- */
export const MapGrid5: React.FC<{
  x: number; y: number; cell: number; opacity?: number;
  winner?: number | null; weights?: number[]; neighbors?: number[]; radiusCells?: number;
  labels?: boolean; pulse?: number; caption?: string;
}> = ({ x, y, cell, opacity = 1, winner = null, weights, neighbors = [], radiusCells, labels = false, pulse = 0 }) => {
  const q = 5;
  const cx = (idx: number) => x + (idx % q) * cell + cell / 2;
  const cy = (idx: number) => y + (q - 1 - Math.floor(idx / q)) * cell + cell / 2;
  const edges: [number, number][] = [];
  for (let i = 0; i < q; i++) for (let j = 0; j < q; j++) {
    const k = i * q + j;
    if (i + 1 < q) edges.push([k, k + q]);
    if (j + 1 < q) edges.push([k, k + 1]);
  }
  return (
    <g opacity={opacity}>
      {weights ? Array.from({ length: q * q }).map((_, i) => (
        <rect key={i} x={x + (i % q) * cell + 2} y={y + (q - 1 - Math.floor(i / q)) * cell + 2}
          width={cell - 4} height={cell - 4} rx={4}
          fill={i === winner ? CORAL : TEAL} fillOpacity={i === winner ? 0.85 : 0.95 * clamp01(weights[i])} />
      )) : null}
      {edges.map(([a, b], idx) => (
        <line key={idx} x1={cx(a)} y1={cy(a)} x2={cx(b)} y2={cy(b)} stroke={INK} strokeOpacity={0.38} strokeWidth={1.8} />
      ))}
      {radiusCells !== undefined && winner !== null ? (
        <circle cx={cx(winner)} cy={cy(winner)} r={Math.max(radiusCells * cell, 0.001)}
          fill="rgba(47,95,107,0.07)" stroke={TEAL} strokeWidth={2.8} strokeDasharray="9 7" />
      ) : null}
      {Array.from({ length: q * q }).map((_, i) => {
        const isW = winner === i;
        const isN = neighbors.includes(i);
        return (
          <circle key={i} cx={cx(i)} cy={cy(i)}
            r={cell * (isW ? 0.2 + 0.03 * pulse : 0.15)}
            fill={isW ? CORAL : isN ? "#7FA9B0" : PANEL}
            stroke={INK} strokeWidth={1.8} />
        );
      })}
      {labels ? Array.from({ length: q * q }).map((_, i) => (
        <text key={i} x={cx(i)} y={cy(i) + cell * 0.05} textAnchor="middle"
          fontFamily={MONO} fontSize={13} fill={DIM}>{i}</text>
      )) : null}
    </g>
  );
};

/* ---------------- slider gauge ---------------- */
export const Gauge: React.FC<{
  x: number; y: number; w: number; label: string; value: string; frac: number; color: string;
}> = ({ x, y, w, label, value, frac, color }) => (
  <g>
    <text x={x} y={y} fontFamily={MONO} fontSize={22} fill={color}>{label} = {value}</text>
    <rect x={x} y={y + 14} width={w} height={13} rx={6} fill="#E4DED1" />
    <rect x={x} y={y + 14} width={w * clamp01(frac)} height={13} rx={6} fill={color} />
  </g>
);
