import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, snapAt,
} from "../lib";
import { MeshPlot, MapGrid5, Gauge } from "../widgets";
import { SceneComp } from "../VideoFrame";

const DOM = { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 };
const lin = (x: number) => x;

const Title: SceneComp = ({ t, data }) => {
  const p = clamp01(0.2 + 0.7 * clamp01(t / 6.5));
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 620, y: 420, w: 680, h: 390 }, DOM);
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={58} fontWeight={700} fill={INK}>
        Two-Dimensional SOM and the Gaussian Neighbourhood
      </text>
      <text x={960} y={350} textAnchor="middle" fontFamily={SANS} fontSize={28} fill={TEAL}>
        A 5×5 mesh of 25 prototypes over 220 points in a square
      </text>
      <g opacity={P(t, 0.4, 1.3)}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.6} fill={TEAL} opacity={0.35} />
        ))}
        <MeshPlot plot={plot} M={snap.M} node={data.node} />
      </g>
      <Label x={960} y={852} text="Gaussian weights decay smoothly with map distance · no hard cutoff" size={23} color={DIM} opacity={P(t, 1.2, 2.2)} />
    </g>
  );
};

const Model2D: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 1010, y: 250, w: 820, h: 500 }, DOM);
  const cell = 84, gx = 200, gy = 280;
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  return (
    <g>
      <Label x={410} y={236} text="Map space: 5×5 fixed grid" size={26} color={INK} weight={700} />
      <MapGrid5 x={gx} y={gy} cell={cell} labels />
      <Label x={410} y={756} text="coordinates (i, j) ∈ {0,…,4}² never move" size={23} color={TEAL} />
      <Label x={410} y={802} text="map neighbours are one grid step apart" size={23} color={DIM} />
      <Label x={1420} y={232} text="Feature space: initial mesh M0 (0.4 to 0.6)" size={25} color={INK} weight={700} />
      <g opacity={P(t, 4.0, 5.0)}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.6} fill={TEAL} opacity={0.35} />
        ))}
        <MeshPlot plot={plot} M={data.M0} node={data.node} />
      </g>
      <Label x={1420} y={812} text="every cell has one prototype vector in feature space" size={23} color={DIM} opacity={P(t, 10.0, 11.0)} />
    </g>
  );
};

/* Gaussian neighbourhood */
const Gaussian: SceneComp = ({ t, data }) => {
  const step = data.steps[0];
  const j: number = step.j, h: number[] = step.h, alpha: number = step.alpha, sigma: number = step.sigma;
  const x: number[] = step.x, M: number[][] = step.M_before;
  const gridX = 250, gridY = 330, cell = 105;
  const heatIn = P(t, 1.0, 2.0), eqIn = P(t, 4.0, 5.0), cmpIn = P(t, 12.0, 13.0), updIn = P(t, 22.0, 23.0);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  const plot = makePlot({ x: 870, y: 460, w: 460, h: 340 }, { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 });
  return (
    <g>
      <Label x={512} y={236} text="Gaussian weights h on the 5×5 map" size={25} color={INK} weight={700} />
      <g opacity={heatIn}>
        <MapGrid5 x={gridX} y={gridY} cell={cell} winner={j} weights={h} labels />
      </g>
      <Label x={512} y={868} text={`winner cell ${j} · σ = ${sigma.toFixed(2)} cells · strongest weight at the winner`} size={22} color={CORAL} opacity={heatIn} />
      {/* top band: equation, caption, hard-radius comparison */}
      <g opacity={eqIn}>
        <Eq name="gaussian_h" x={1360} y={236} height={86} anchor="middle" />
      </g>
      <Label x={1310} y={360} text="r_c = winner map coordinate · r_j = another cell" size={20} color={DIM} opacity={P(t, 6.0, 7.0)} />
      <g opacity={cmpIn}>
        <rect x={1600} y={230} width={280} height={170} rx={12} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.12} />
        <Label x={1740} y={270} text="hard radius" size={22} color={TEAL} weight={700} />
        <Label x={1740} y={314} text="inside: 1" size={21} color={DIM} mono />
        <Label x={1740} y={352} text="outside: 0" size={21} color={DIM} mono />
      </g>
      {/* lower-left: feature-space plot */}
      <Label x={1100} y={426} text="Feature space: one real update" size={22} color={INK} weight={700} opacity={updIn} />
      <g opacity={updIn}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.2} fill={TEAL} opacity={0.3} />
        ))}
        {h.map((w, i) => (
          <circle key={i} cx={plot.X(M[i][0])} cy={plot.Y(M[i][1])} r={4 + 5 * w}
            fill={i === j ? CORAL : "#7FA9B0"} opacity={0.45 + 0.55 * w} />
        ))}
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={10} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 14} y={plot.Y(x[1]) - 10} text="x" size={22} color={BLUE} weight={700} anchor="start" />
      </g>
      <Label x={1100} y={838} text="circle size and opacity follow h" size={20} color={DIM} opacity={updIn} />
      {/* lower-right: update rule and notes */}
      <g opacity={P(t, 16.0, 17.0)}>
        <rect x={1350} y={416} width={530} height={430} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
        <Eq name="mesh_update" x={1615} y={440} height={44} anchor="middle" />
        <Label x={1615} y={530} text={`α(t) = ${alpha.toFixed(3)}`} size={23} color={CORAL} mono />
        <Label x={1615} y={570} text="h is largest at the winner" size={21} color={DIM} />
        <Label x={1615} y={604} text="and fades smoothly with map distance" size={20} color={DIM} />
        <Label x={1615} y={660} text="every prototype moves" size={22} color={TEAL} weight={700} />
        <Label x={1615} y={696} text="scaled by its own h" size={22} color={TEAL} weight={700} />
        <Label x={1615} y={752} text="the weights shown here are the real" size={20} color={DIM} />
        <Label x={1615} y={786} text="h array of this update" size={20} color={DIM} />
      </g>
    </g>
  );
};

const GaussSched: SceneComp = ({ t }) => {
  const W = 700, x0 = 1080, yTop = 320, h = 150;
  const curve = (f: (x: number) => number, y0: number) => {
    const pts: string[] = [];
    for (let i = 0; i <= 40; i++) {
      const s = i / 40;
      pts.push(`${x0 + s * W},${y0 + h - f(s) * h}`);
    }
    return pts.join(" ");
  };
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  const p = 0.3 + 0.1 * Math.sin(t * 0.6);
  const alpha = 0.35 + (0.04 - 0.35) * p;
  const sigma = 2.5 + (0.35 - 2.5) * p;
  return (
    <g>
      <Eq name="gauss_sched" x={640} y={270} height={160} anchor="middle" />
      <Label x={640} y={500} text="progress = t / (total − 1)   ·   t = 0 … 7699" size={24} color={DIM} />
      <Label x={640} y={548} text="α controls step size · σ controls neighbourhood width" size={23} color= {TEAL} />
      <g opacity={P(t, 1.0, 2.0)}>
        <text x={x0} y={270} fontFamily={MONO} fontSize={23} fill={CORAL}>α(t): 0.35 → 0.04</text>
        <line x1={x0} y1={yTop} x2={x0} y2={yTop + h} stroke={INK} strokeOpacity={0.25} />
        <line x1={x0} y1={yTop + h} x2={x0 + W} y2={yTop + h} stroke={INK} strokeOpacity={0.25} />
        <polyline points={curve((s) => 0.35 + (0.04 - 0.35) * s, yTop)} fill="none" stroke={CORAL} strokeWidth={4} />
        <circle cx={x0 + p * W} cy={yTop + h - alpha * h} r={8 + pulse} fill={CORAL} />
        <text x={x0} y={yTop + h + 34} fontFamily={MONO} fontSize={19} fill={DIM}>0</text>
        <text x={x0 + W} y={yTop + h + 34} textAnchor="end" fontFamily={MONO} fontSize={19} fill={DIM}>total − 1</text>
      </g>
      <g opacity={P(t, 5.0, 6.0)}>
        <text x={x0} y={580} fontFamily={MONO} fontSize={23} fill= {TEAL}>σ(t): 2.5 → 0.35 cells</text>
        <line x1={x0} y1={620} x2={x0} y2={620 + h} stroke={INK} strokeOpacity={0.25} />
        <line x1={x0} y1={620 + h} x2={x0 + W} y2={620 + h} stroke={INK} strokeOpacity={0.25} />
        <polyline points={curve((s) => (2.5 + (0.35 - 2.5) * s) / 2.5, 620)} fill="none" stroke={TEAL} strokeWidth={4} />
        <circle cx={x0 + p * W} cy={620 + h - sigma / 2.5 * h} r={8 + pulse} fill={TEAL} />
        <text x={x0} y={850} textAnchor="middle" fontFamily={SANS} fontSize={23} fill={CORAL} fontWeight={700}>
          {`at progress ${p.toFixed(2)}: α = ${alpha.toFixed(3)}, σ = ${sigma.toFixed(2)}`}
        </text>
      </g>
    </g>
  );
};

const MeshData: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 420, y: 245, w: 1080, h: 520 }, DOM);
  const nPts = Math.ceil(220 * P(t, 0.4, 3.0, lin));
  return (
    <g>
      <PlotPanel plot={plot} labels />
      {data.X.slice(0, nPts).map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4.2} fill={TEAL} opacity={0.55} />
      ))}
      <g opacity={P(t, 8.0, 9.0)}>
        <MeshPlot plot={plot} M={data.M0} node={data.node} />
      </g>
      <g opacity={P(t, 14.0, 15.0)}>
        <Chip x={960} y={232} text="220 uniform points" color={TEAL} fontSize={24} />
      </g>
      <Label x={960} y={824} text="Initial mesh: axis = linspace(0.4, 0.6, 5) for both coordinates" size={23} color={CORAL} mono opacity={P(t, 10.0, 11.0)} />
      <Label x={960} y={862} text="Map coordinates: node_mesh (25×2) · initial prototypes: M0_mesh (25×2)" size={21} color={DIM} opacity={P(t, 14.0, 15.0)} />
    </g>
  );
};

const MeshStep: SceneComp = ({ t, data }) => {
  const step = data.steps[0];
  const plot = makePlot({ x: 1000, y: 470, w: 840, h: 390 }, DOM);
  const j: number = step.j, h: number[] = step.h;
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const x: number[] = step.x;
  const moveP = P(t, 14.0, 21.0, easeInOut);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <Label x={390} y={232} text="Gaussian weights on the 5×5 map (this real step)" size={24} color={INK} weight={700} />
      <MapGrid5 x={195} y={262} cell={78} winner={j} weights={h} labels />
      <g opacity={P(t, 8.0, 9.0)}>
        <Gauge x={110} y={690} w={640} label="α(t)" value={step.alpha.toFixed(3)} frac={step.alpha / 0.35} color={CORAL} />
        <Gauge x={110} y={780} w={640} label="σ(t)" value={`${step.sigma.toFixed(2)} cells`} frac={step.sigma / 2.5} color={TEAL} />
        <Label x={390} y={862} text="brightest cell = winner · weights fade smoothly" size={21} color={DIM} />
      </g>
      <g opacity={P(t, 4.0, 5.0)}>
        <rect x={910} y={216} width={960} height={205} rx={16} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.14} />
        <Eq name="code_h" x={1390} y={232} height={70} anchor="middle" />
        <Eq name="mesh_update" x={1390} y={322} height={52} anchor="middle" />
      </g>
      <Label x={1390} y={456} text="Feature space: all 25 prototypes move, scaled by h" size={24} color={INK} weight={700} opacity={P(t, 10.0, 11.0)} />
      <g opacity={P(t, 10.0, 11.0)}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.2} fill={TEAL} opacity={0.3} />
        ))}
        <MeshPlot plot={plot} M={M} node={data.node} ring={j} pulse={pulse} r={6}
          colorAt={(i) => (i === j ? CORAL : h[i] > 0.15 ? "#7FA9B0" : "#CFC9BC")} />
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={11} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 12} text="x" size={23} color={BLUE} weight={700} anchor="start" />
      </g>
    </g>
  );
};

const MeshTraining: SceneComp = ({ t, data }) => {
  const p = P(t, 1.0, 40.0, lin);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 70, y: 250, w: 850, h: 540 }, DOM);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.2} fill={TEAL} opacity={0.3} />
      ))}
      <MeshPlot plot={plot} M={snap.M} node={data.node} />
      <Label x={495} y={232} text="Feature space: mesh during training (actual snapshots)" size={24} color={INK} weight={700} />
      <Label x={495} y={832} text={`step t = ${snap.t} / ${data.total}   ·   epoch ${snap.epoch} / ${data.epochs}`} size={23} color={DIM} mono />
      <rect x={990} y={250} width={860} height={430} rx={16} fill={PANEL} fillOpacity={0.78} stroke={INK} strokeOpacity={0.12} />
      <Label x={1420} y={296} text="progress through training" size={25} color={INK} weight={700} />
      <rect x={1040} y={326} width={760} height={18} rx={9} fill="#E4DED1" />
      <rect x={1040} y={326} width={760 * p} height={18} rx={9} fill={CORAL} />
      {[0, 10, 20, 30, 34].map((ep) => (
        <text key={ep} x={1040 + 760 * (ep / 34)} y={374} textAnchor="middle" fontFamily={MONO} fontSize={19} fill={DIM}>ep {ep}</text>
      ))}
      <Gauge x={1040} y={470} w={740} label="α(t)" value={snap.alpha.toFixed(3)} frac={snap.alpha / 0.35} color={CORAL} />
      <Gauge x={1040} y={570} w={740} label="σ(t)" value={`${snap.sigma.toFixed(2)} cells`} frac={snap.sigma / 2.5} color= {TEAL} />
      <Label x={1420} y={710} text="early: broad σ lets distant cells cooperate" size={22} color={DIM} opacity={P(t, 10.0, 11.0)} />
      <Label x={1420} y={754} text="late: σ < 1 cell → local refinement only" size={22} color={DIM} opacity={P(t, 27.0, 28.0)} />
      <Label x={1420} y={818} text="grid links stay fixed in order; lengths and angles change" size={22} color= {TEAL} opacity={P(t, 35.0, 36.0)} />
    </g>
  );
};

const MeshResult: SceneComp = ({ t, data }) => {
  const mid = data.snapshots.find((s: any) => s.epoch === 18) ?? data.snapshots[Math.floor(data.snapshots.length / 2)];
  const panels = [
    { M: data.M0, title: "initial", note: "regular central mesh" },
    { M: mid.M, title: `after epoch ${mid.epoch}`, note: "expanding and bending" },
    { M: data.final, title: "after training", note: "covers the square" },
  ];
  const dom = { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 };
  return (
    <g>
      {panels.map((panel, i) => {
        const plot = makePlot({ x: 58 + i * 610, y: 310, w: 555, h: 390 }, dom);
        const op = P(t, 0.4 + i * 0.9, 1.3 + i * 0.9);
        return (
          <g key={i} opacity={op}>
            <Label x={335 + i * 610} y={252} text={panel.title} size={27} color={INK} weight={700} />
            <PlotPanel plot={plot} labels={false} />
            {data.X.map((pt: number[], k: number) => (
              <circle key={k} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={2.8} fill={TEAL} opacity={0.32} />
            ))}
            <MeshPlot plot={plot} M={panel.M} node={data.node} edgeWidth={2} r={5} />
            <Label x={335 + i * 610} y={746} text={panel.note} size={22} color={i === 2 ? CORAL : DIM} weight={i === 2 ? 700 : 400} />
          </g>
        );
      })}
      <Label x={960} y={814} text="The mesh adapts to the square and keeps its grid connectivity." size={25} color={INK} weight={700} opacity={P(t, 8.0, 9.0)} />
      <Label x={960} y={856} text="It can still stretch and shear: SOM encourages order, not distortion-free topology." size={23} color= {TEAL} opacity={P(t, 14.0, 15.0)} />
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, model2d: Model2D, gaussian: Gaussian, gauss_sched: GaussSched,
  mesh_data: MeshData, mesh_step: MeshStep, mesh_training: MeshTraining, mesh_result: MeshResult,
};
