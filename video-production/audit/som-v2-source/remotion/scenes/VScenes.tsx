import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, mixHex, snapAt, Plot,
} from "../lib";
import { SceneComp } from "../VideoFrame";

const DOM_MAIN = { xmin: -1.25, xmax: 1.25, ymin: -0.78, ymax: 1.20 };
const lin = (x: number) => x;

const VPoints: React.FC<{ plot: Plot; X: number[][]; opacity?: number; n?: number }> = ({ plot, X, opacity = 0.5, n }) => (
  <g>
    {X.slice(0, n ?? X.length).map((pt, i) => (
      <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4} fill={TEAL} opacity={opacity} />
    ))}
  </g>
);

const Chain: React.FC<{
  plot: Plot; M: number[][]; r?: number; colorAt?: (i: number) => string;
  lineOpacity?: number; lineColor?: string; ring?: number | null; ringColor?: string;
  selected?: number[]; selectedColor?: string; pulse?: number;
}> = ({ plot, M, r = 7, colorAt, lineOpacity = 0.75, lineColor = "#8C3B26", ring = null, ringColor = CORAL, selected = [], selectedColor = TEAL, pulse = 0 }) => (
  <g>
    {M.map((p, i) => i < M.length - 1 ? (
      <line key={i} x1={plot.X(p[0])} y1={plot.Y(p[1])} x2={plot.X(M[i + 1][0])} y2={plot.Y(M[i + 1][1])}
        stroke={lineColor} strokeWidth={2.4} opacity={lineOpacity} />
    ) : null)}
    {M.map((p, i) => {
      const isSel = selected.includes(i);
      const isRing = ring === i;
      return (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])}
          r={isRing ? r + 2 + pulse : isSel ? r + 1 : r}
          fill={isRing ? ringColor : isSel ? selectedColor : (colorAt && colorAt(i)) ? colorAt(i) : chainColor(i, M.length)}
          stroke={INK} strokeWidth={1.4} />
      );
    })}
  </g>
);

/* ------------------------------------------------------------ title */
const Title: SceneComp = ({ t, data }) => {
  const p = clamp01(t / 7.2) * 0.42;
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 640, y: 420, w: 640, h: 350 }, { xmin: -1.2, xmax: 1.2, ymin: -0.78, ymax: 1.2 });
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={66} fontWeight={700} fill={INK}>
        How SOM Learns: V-Shaped Data
      </text>
      <text x={960} y={350} textAnchor="middle" fontFamily={SANS} fontSize={27} fill={TEAL}>
        A one-dimensional chain of 20 prototypes adapts to 150 observations
      </text>
      <g opacity={P(t, 0.4, 1.3)}>
        <PlotPanel plot={plot} labels={false} />
        <VPoints plot={plot} X={data.X} opacity={0.45} />
        <Chain plot={plot} M={snap.M} r={6.5} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ data */
const Data: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 420, y: 248, w: 1080, h: 505 }, { xmin: -1.22, xmax: 1.22, ymin: -0.16, ymax: 1.16 });
  const nPts = Math.ceil(150 * P(t, 0.3, 3.6, lin));
  const apexOp = P(t, 1.4, 2.2) * (1 - P(t, 6.0, 6.8));
  const armsOp = P(t, 2.6, 3.4) * (1 - P(t, 7.4, 8.2));
  const axesOp = P(t, 12.6, 13.4);
  return (
    <g>
      <Label x={70} y={244} text="Xv: (side·u, u) + noise" size={18} color={DIM} anchor="start" mono opacity={P(t, 0.4, 1.2)} />
      <Label x={70} y={270} text="u ∈ [0,1], side ∈ {−1, +1}" size={17} color={DIM} anchor="start" mono opacity={P(t, 0.6, 1.4)} />
      <PlotPanel plot={plot} labels={false} opacity={P(t, 0.2, 0.9)} />
      <VPoints plot={plot} X={data.X} n={nPts} opacity={0.72} />
      {/* apex annotation */}
      <g opacity={apexOp}>
        <line x1={plot.X(0)} y1={plot.Y(-0.02)} x2={plot.X(-0.62)} y2={plot.Y(-0.1)} stroke={CORAL} strokeWidth={2} />
        <circle cx={plot.X(0)} cy={plot.Y(0)} r={7} fill="none" stroke={CORAL} strokeWidth={2} />
        <Label x={plot.X(-0.64)} y={plot.Y(-0.1) + 6} text="apex at the bottom" size={19} color={CORAL} weight={700} anchor="end" />
      </g>
      <g opacity={axesOp}>
        <Label x={plot.X(0.6)} y={plot.Y(-0.14)} text="x₁ (feature 1)" size={18} color={DIM} />
        <Label x={plot.X(-1.16)} y={plot.Y(0.62)} text="x₂ (feature 2)" size={18} color={DIM} anchor="start" />
        <Chip x={960} y={214} text="150 unlabeled observations in feature space" color={TEAL} opacity={axesOp} fontSize={19} />
      </g>
      <Label x={960} y={778} text="the algorithm is not told which arm a point belongs to" size={19} color={DIM} opacity={P(t, 6.2, 7.0)} />
    </g>
  );
};

/* ------------------------------------------------------------ setup: map space vs feature space */
const Setup: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 960, y: 250, w: 870, h: 495 }, DOM_MAIN);
  const n = 20;
  const mapX0 = 150, mapX1 = 840, mapY = 352;
  const mx = (i: number) => mapX0 + (i / (n - 1)) * (mapX1 - mapX0);
  const mapOp = P(t, 0.3, 1.2);
  const hiNeigh = P(t, 6.0, 6.8);
  const featOp = P(t, 12.4, 13.3);
  const straightOp = P(t, 18.6, 19.4);
  return (
    <g>
      {/* map space */}
      <Label x={495} y={244} text="Map space: node_v — a 1-D chain of 20 nodes" size={22} color={INK} weight={700} opacity={mapOp} />
      <g opacity={mapOp}>
        {Array.from({ length: n - 1 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={mapY} x2={mx(i + 1)} y2={mapY} stroke={INK} strokeOpacity={0.4} strokeWidth={2} />
        ))}
        {Array.from({ length: n }).map((_, i) => {
          const isCenter = i === 8;
          const isNb = i === 7 || i === 9;
          return (
            <g key={i}>
              <circle cx={mx(i)} cy={mapY} r={isCenter ? 15 : 11}
                fill={isCenter && hiNeigh > 0 ? CORAL : isNb && hiNeigh > 0 ? "#7FA9B0" : chainColor(i, n)}
                stroke={INK} strokeWidth={1.5} />
              {(i === 0 || i === n - 1 || i === 8) ? (
                <text x={mx(i)} y={mapY + 34} textAnchor="middle" fontFamily={MONO} fontSize={15} fill={DIM}>{i}</text>
              ) : null}
            </g>
          );
        })}
        {hiNeigh > 0 ? (
          <g opacity={hiNeigh}>
            <rect x={mx(7) - 16} y={mapY - 24} width={mx(9) - mx(7) + 32} height={48} rx={14}
              fill="none" stroke={TEAL} strokeWidth={2.4} strokeDasharray="7 5" />
            <Label x={mx(8)} y={mapY - 42} text="fixed neighbours of node 8" size={18} color={TEAL} weight={700} />
          </g>
        ) : null}
        <Label x={495} y={438} text="node_v = np.c_[np.arange(20), np.zeros(20)]" size={18} color={DIM} mono opacity={P(t, 3.0, 3.8)} />
        <Label x={495} y={468} text="coordinates on the grid are fixed" size={18} color={TEAL} opacity={P(t, 3.2, 4.0)} />
      </g>
      {/* feature space */}
      <Label x={1395} y={236} text="Feature space: initial weight vectors M0_v" size={22} color={INK} weight={700} opacity={featOp} />
      <g opacity={featOp}>
        <PlotPanel plot={plot} labels={false} />
        <VPoints plot={plot} X={data.X} opacity={0.35} />
        <Chain plot={plot} M={data.M0} r={7.5} />
        <Label x={plot.X(0.55)} y={plot.Y(-0.6) + 34} text="straight vertical chain" size={19} color={DIM} opacity={straightOp} />
        <Label x={plot.X(0.55) + 14} y={plot.Y(0.35)} text="M0_v" size={20} color={CORAL} weight={700} anchor="start" opacity={straightOp} />
        <Label x={1395} y={772} text="weights live in feature space (x₁, x₂)" size={18} color={DIM} opacity={P(t, 15.0, 15.8)} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ one update step */
const Step: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 60, y: 238, w: 850, h: 520 }, DOM_MAIN);
  const steps = data.steps as any[];
  // mid-training window (t = 2995 ... 3001): visible, moderate moves
  const baseIdx = 8;
  let step = steps[baseIdx];
  let xP = 0, bmuP = 0, radP = 0, moveP = 0;
  if (t < 22.8) {
    xP = P(t, 0.5, 1.2);
    bmuP = P(t, 5.8, 6.6);
    radP = P(t, 11.8, 12.6);
    moveP = P(t, 17.8, 21.6, easeInOut);
  } else {
    const tau0 = t - 22.8;
    const per = 1.7;
    const si = Math.min(baseIdx + 6, baseIdx + 1 + Math.floor(tau0 / per));
    step = steps[si];
    const tau = tau0 - (si - baseIdx - 1) * per;
    xP = P(tau, 0.02, 0.2);
    bmuP = P(tau, 0.2, 0.42);
    radP = P(tau, 0.42, 0.62);
    moveP = P(tau, 0.62, 1.45, easeInOut);
  }
  const mb: number[][] = step.M_before;
  const ma: number[][] = step.M_after;
  const j: number = step.j;
  const nbrs: number[] = step.neighbours;
  const x: number[] = step.x;
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  // mini map chain
  const mx0 = 1030, mx1 = 1810, my = 590;
  const mx = (i: number) => mx0 + (i / 19) * (mx1 - mx0);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      <VPoints plot={plot} X={data.X} opacity={0.42} />
      {/* arrows from old position to new position */}
      {nbrs.map((i) => {
        const p0 = mb[i], p1 = ma[i];
        if (moveP <= 0 || Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.004) return null;
        return (
          <line key={i} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
            stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.2 : 2} opacity={0.85 * moveP} />
        );
      })}
      <Chain plot={plot} M={M} r={7}
        ring={bmuP > 0 ? j : null}
        pulse={pulse}
        selected={radP > 0 ? nbrs : []}
        colorAt={(i) => i === j && bmuP > 0 ? CORAL : ""} />
      <g opacity={xP}>
        <line x1={plot.X(x[0])} y1={plot.Y(x[1])} x2={plot.X(M[j][0])} y2={plot.Y(M[j][1])}
          stroke={BLUE} strokeOpacity={0.5} strokeWidth={1.8} strokeDasharray="5 5" />
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={14} fill={BLUE} stroke={INK} strokeWidth={2} />
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={9} fill="none" stroke={PANEL} strokeWidth={2} />
        <Chip x={plot.X(x[0]) + (x[0] > 0.6 ? -60 : 60)} y={plot.Y(x[1]) - 24} text="sample x" color={BLUE} opacity={xP} fontSize={19} />
      </g>
      {/* right panel */}
      <g opacity={P(t, 0.2, 0.8)}>
        <rect x={960} y={240} width={880} height={525} rx={16} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.1} />
      </g>
      <Eq name={t >= 5.7 ? "v_step_2" : "v_step_1"} x={1400} y={252} height={86} opacity={P(t, 0.5, 1.3)} />
      {/* live values */}
      <Label x={1000} y={430} text={`step t = ${step.t}`} size={20} color={DIM} anchor="start" mono opacity={xP} />
      <Label x={1000} y={462} text={`α(t) = ${step.eps.toFixed(3)}`} size={20} color={CORAL} anchor="start" mono opacity={xP} />
      <rect x={1180} y={450} width={220} height={10} rx={5} fill="#E4DED1" opacity={xP} />
      <rect x={1180} y={450} width={220 * step.eps} height={10} rx={5} fill={CORAL} opacity={xP} />
      <Label x={1000} y={494} text={`r(t) = ${step.r.toFixed(3)}`} size={20} color={TEAL} anchor="start" mono opacity={xP} />
      <rect x={1180} y={482} width={220} height={10} rx={5} fill="#E4DED1" opacity={xP} />
      <rect x={1180} y={482} width={220 * (step.r / 2.0)} height={10} rx={5} fill={TEAL} opacity={xP} />
      {/* mini map chain */}
      <Label x={1420} y={548} text="map chain: node indices 0 … 19 (fixed)" size={18} color={DIM} opacity={P(t, 1.2, 2.0)} />
      <g opacity={P(t, 1.2, 2.0)}>
        {Array.from({ length: 19 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={INK} strokeOpacity={0.32} strokeWidth={1.6} />
        ))}
        {Array.from({ length: 20 }).map((_, i) => (
          <circle key={i} cx={mx(i)} cy={my} r={i === j && bmuP > 0 ? 9 : 7}
            fill={i === j && bmuP > 0 ? CORAL : radP > 0 && nbrs.includes(i) ? "#7FA9B0" : "#E4DED1"}
            stroke={INK} strokeWidth={1.2} />
        ))}
        {radP > 0 && step.r > 0.25 ? (
          <g opacity={radP}>
            <line x1={mx(j) - Math.min(step.r, 19) * ((mx1 - mx0) / 19)} y1={my + 24}
              x2={mx(j) + Math.min(step.r, 19) * ((mx1 - mx0) / 19)} y2={my + 24}
              stroke={TEAL} strokeWidth={2.4} />
            <text x={mx(j)} y={my + 46} textAnchor="middle" fontFamily={MONO} fontSize={15} fill={TEAL}>
              radius r ≈ {step.r.toFixed(1)} nodes
            </text>
          </g>
        ) : null}
      </g>
      {/* legend */}
      <g opacity={P(t, 0.8, 1.6)}>
        <circle cx={1010} cy={690} r={7} fill={TEAL} opacity={0.7} />
        <Label x={1024} y={696} text="data" size={17} color={DIM} anchor="start" />
        <circle cx={1100} cy={690} r={7} fill={PANEL} stroke={INK} />
        <Label x={1114} y={696} text="neuron" size={17} color={DIM} anchor="start" />
        <circle cx={1210} cy={690} r={8} fill={CORAL} />
        <Label x={1226} y={696} text="BMU" size={17} color={DIM} anchor="start" />
        <circle cx={1290} cy={690} r={8} fill={BLUE} />
        <Label x={1306} y={696} text="input x" size={17} color={DIM} anchor="start" />
        <circle cx={1390} cy={690} r={8} fill="#7FA9B0" />
        <Label x={1406} y={696} text="updated neighbour" size={17} color={DIM} anchor="start" />
      </g>
      <Label x={1400} y={748} text="BMU = the closest weight vector to x ; its map neighbours move too" size={17} color={DIM} opacity={P(t, 1.6, 2.4)} />
    </g>
  );
};

/* ------------------------------------------------------------ training animation */
const Training: SceneComp = ({ t, data }) => {
  const p = clamp01((t - 0.8) / 43.2);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 70, y: 240, w: 870, h: 462 }, DOM_MAIN);
  const mx0 = 1080, mx1 = 1800, my = 330;
  const mx = (i: number) => mx0 + (i / 19) * (mx1 - mx0);
  const epochs = data.epochs;
  const barX = 110, barW = 790, barY = 742;
  return (
    <g>
      <Label x={505} y={236} text="Feature space: the chain adapts to the data" size={21} color={INK} weight={700} />
      <PlotPanel plot={plot} labels={false} />
      <VPoints plot={plot} X={data.X} opacity={0.38} />
      <Chain plot={plot} M={snap.M} r={6.5} />
      {/* progress bar */}
      <rect x={barX} y={barY} width={barW} height={10} rx={5} fill="#E4DED1" />
      <rect x={barX} y={barY} width={barW * p} height={10} rx={5} fill={CORAL} />
      {[5, 20, 35].map((ep) => (
        <g key={ep}>
          <line x1={barX + barW * (ep / epochs)} y1={barY - 4} x2={barX + barW * (ep / epochs)} y2={barY + 14}
            stroke={INK} strokeOpacity={0.4} strokeWidth={1.5} />
          <text x={barX + barW * (ep / epochs)} y={barY + 30} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={DIM}>
            ep {ep}
          </text>
        </g>
      ))}
      <Label x={940} y={726} text={`step ${snap.t} / ${data.total}`} size={17} color={DIM} anchor="end" mono />
      {/* right side: fixed map chain */}
      <Label x={1440} y={268} text="Map space: node order stays fixed" size={21} color={INK} weight={700} />
      {Array.from({ length: 19 }).map((_, i) => (
        <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={INK} strokeOpacity={0.32} strokeWidth={1.6} />
      ))}
      {Array.from({ length: 20 }).map((_, i) => (
        <circle key={i} cx={mx(i)} cy={my} r={8} fill={chainColor(i, 20)} stroke={INK} strokeWidth={1.3} />
      ))}
      <Label x={mx0} y={my + 30} text="node 0" size={15} color={DIM} anchor="start" mono />
      <Label x={mx1} y={my + 30} text="node 19" size={15} color={DIM} anchor="end" mono />
      {/* gauges */}
      <Label x={1080} y={430} text={`epoch ${snap.epoch} / ${data.epochs}`} size={22} color={INK} weight={700} anchor="start" mono />
      <Label x={1080} y={476} text={`α(t) = ${snap.eps.toFixed(2)}`} size={20} color={CORAL} anchor="start" mono />
      <rect x={1080} y={488} width={400} height={12} rx={6} fill="#E4DED1" />
      <rect x={1080} y={488} width={400 * snap.eps} height={12} rx={6} fill={CORAL} />
      <Label x={1080} y={536} text={`r(t) = ${snap.r.toFixed(2)}`} size={20} color={TEAL} anchor="start" mono />
      <rect x={1080} y={548} width={400} height={12} rx={6} fill="#E4DED1" />
      <rect x={1080} y={548} width={400 * (snap.r / 2.0)} height={12} rx={6} fill={TEAL} />
      <Label x={1080} y={620} text="local updates early → fine local tuning late" size={19} color={DIM} anchor="start" />
      <Label x={1080} y={664} text="every frame is an actual training snapshot" size={18} color={DIM} anchor="start" />
      <Label x={1080} y={694} text="the grid edges never change; weights move" size={18} color={DIM} anchor="start" />
      <Label x={1080} y={748} text="colour = position along the chain (node 0 → 19)" size={17} color={DIM} anchor="start" />
    </g>
  );
};

/* ------------------------------------------------------------ final comparison */
const Result: SceneComp = ({ t, data }) => {
  const snaps = data.snapshots as any[];
  const midKey = snaps.find((s) => s.t === 3000) ?? snaps[Math.floor(snaps.length / 2)];
  const panels = [
    { M: data.M0, title: "Initial (t = 0)", sub: "straight chain" },
    { M: midKey.M, title: "Epoch 20 (t = 3000)", sub: "intermediate snapshot" },
    { M: data.final, title: "Final (epoch 40)", sub: "adapted chain" },
  ];
  const b1 = P(t, 6.4, 7.2);
  const b2 = P(t, 13.0, 13.8);
  const b3 = P(t, 19.4, 20.2);
  return (
    <g>
      {panels.map((pn, i) => {
        const op = P(t, 0.4 + i * 0.6, 1.2 + i * 0.6);
        const plot = makePlot({ x: 88 + i * 600, y: 292, w: 544, h: 340 }, DOM_MAIN);
        return (
          <g key={i} opacity={op}>
            <rect x={70 + i * 600} y={236} width={580} height={430} rx={16} fill={PANEL} fillOpacity={0.62} stroke={INK} strokeOpacity={0.1} />
            <Label x={360 + i * 600} y={270} text={pn.title} size={21} color={i === 2 ? CORAL : INK} weight={700} />
            <PlotPanel plot={plot} labels={false} />
            <VPoints plot={plot} X={data.X} opacity={0.34} />
            <Chain plot={plot} M={pn.M} r={5.5} />
            <Label x={360 + i * 600} y={654} text={pn.sub} size={17} color={DIM} />
          </g>
        );
      })}
      {/* chain order legend */}
      <g opacity={P(t, 1.6, 2.6)}>
        <Label x={70} y={710} text="chain order:" size={17} color={DIM} anchor="start" />
        {Array.from({ length: 20 }).map((_, i) => (
          <circle key={i} cx={200 + i * 26} cy={704} r={7} fill={chainColor(i, 20)} stroke={INK} strokeWidth={1} />
        ))}
        <Label x={740} y={710} text="0 → 19" size={16} color={DIM} anchor="start" mono />
      </g>
      <g opacity={b1}>
        <Chip x={1090} y={706} text="learned from the data, without labels" color={TEAL} opacity={b1} fontSize={18} />
      </g>
      <g opacity={b2}>
        <Chip x={560} y={748} text="order preserved: neighbours on the chain stay neighbours in the data" color={CORAL} opacity={b2} fontSize={18} />
      </g>
      <g opacity={b3}>
        <Label x={1450} y={758} text="not distortion-free: the map may stretch or fold" size={18} color={GOLD} opacity={b3} />
      </g>
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, data: Data, setup: Setup, step: Step, training: Training, result: Result,
};
