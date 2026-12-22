import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, snapAt, Plot,
} from "../lib";
import { VCloud, VChain, MapGrid5, Gauge } from "../widgets";
import { SceneComp } from "../VideoFrame";

const DOM = { xmin: -1.25, xmax: 1.25, ymin: -0.2, ymax: 1.2 };
const lin = (x: number) => x;

/* title */
const Title: SceneComp = ({ t, data }) => {
  const p = clamp01(0.55 + 0.4 * clamp01(t / 6.5));
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 620, y: 420, w: 680, h: 390 }, DOM);
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={68} fontWeight={700} fill={INK}>
        Self-Organizing Maps
      </text>
      <text x={960} y={352} textAnchor="middle" fontFamily={SANS} fontSize={30} fill={TEAL}>
        Unsupervised organization of high-dimensional observations
      </text>
      <g opacity={P(t, 0.4, 1.3)}>
        <PlotPanel plot={plot} labels={false} />
        <VCloud plot={plot} X={data.X} opacity={0.4} />
        <VChain plot={plot} M={snap.M} r={6.5} />
      </g>
      <Label x={960} y={852} text="prototypes live in feature space · their grid positions are fixed" size={23} color={DIM} opacity={P(t, 1.2, 2.2)} />
    </g>
  );
};

/* what is a SOM */
const Intro: SceneComp = ({ t }) => {
  const card = (i: number) => P(t, 0.4 + i * 0.9, 1.3 + i * 0.9);
  const cloud = Array.from({ length: 34 }).map((_, i) => {
    const a = i * 2.399 + 0.4;
    const r = 18 + 58 * Math.sqrt((i + 0.5) / 34);
    return { x: 742 + Math.cos(a) * r * 1.15, y: 462 + Math.sin(a) * r * 0.82 };
  });
  return (
    <g>
      {/* unsupervised learning + Kohonen */}
      <g opacity={card(0)}>
        <rect x={70} y={250} width={505} height={560} rx={16} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
        <Label x={322} y={312} text="Unsupervised learning" size={28} color={INK} weight={700} />
        <Label x={322} y={376} text="No labels or target outputs" size={23} color={DIM} />
        <Label x={322} y={416} text="The data reveal their own structure" size={22} color={DIM} />
        <line x1={120} y1={458} x2={525} y2={458} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
        <Label x={322} y={514} text="Teuvo Kohonen · early 1980s" size={25} color={CORAL} weight={700} />
        <Label x={322} y={554} text="Introduced the Self-Organizing Map" size={21} color={DIM} />
        <Label x={322} y={650} text="A fixed grid of prototypes" size={23} color={TEAL} weight={700} />
        <Label x={322} y={688} text="organizes the data." size={23} color={TEAL} weight={700} />
      </g>
      {/* data -> ordered map */}
      <g opacity={card(1)}>
        <rect x={610} y={250} width={605} height={560} rx={16} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
        <Label x={912} y={312} text="From observations to an ordered map" size={26} color={INK} weight={700} />
        {cloud.map((p, i) => (
          <circle key={i} cx={p.x} cy={p.y} r={6} fill={TEAL} opacity={0.55} />
        ))}
        <Label x={742} y={604} text="high-dimensional observations" size={16} color={DIM} />
        <line x1={846} y1={462} x2={972} y2={462} stroke={CORAL} strokeWidth={4} />
        <polygon points="972,448 1000,462 972,476" fill={CORAL} />
        <Label x={923} y={438} text="SOM" size={22} color={CORAL} weight={700} />
        {Array.from({ length: 16 }).map((_, i) => {
          const r = Math.floor(i / 4), c = i % 4;
          const win = i === 5;
          const shade = 0.22 + 0.11 * ((r + c) % 3);
          return (
            <g key={i}>
              <rect x={1015 + c * 38} y={392 + r * 38} width={34} height={34} rx={4}
                fill={win ? CORAL : TEAL} fillOpacity={win ? 0.85 : shade} stroke={INK} strokeWidth={1.3} />
            </g>
          );
        })}
        <Label x={1092} y={604} text="ordered low-dimensional map" size={16} color={DIM} />
        <Label x={912} y={676} text="Neighbouring cells learn to represent" size={23} color={TEAL} weight={700} />
        <Label x={912} y={714} text="similar observations." size={23} color={TEAL} weight={700} />
        <Label x={912} y={764} text="Neighbourhood structure is encouraged." size={21} color={DIM} />
      </g>
      {/* applications */}
      <g opacity={card(2)}>
        <rect x={1250} y={250} width={590} height={560} rx={16} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
        <Label x={1545} y={312} text="Applications" size={28} color={INK} weight={700} />
        {[
          "Exploratory data analysis",
          "Pattern organization",
          "Visualization of complex data",
        ].map((txt, i) => (
          <g key={i} opacity={P(t, 2.2 + i * 0.8, 3.0 + i * 0.8)}>
            <circle cx={1310} cy={396 + i * 72} r={7} fill={CORAL} />
            <text x={1340} y={405 + i * 72} fontFamily={SANS} fontSize={24} fill={INK}>{txt}</text>
          </g>
        ))}
        <line x1={1300} y1={604} x2={1790} y2={604} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
        <Label x={1545} y={656} text="A structured, visual summary" size={22} color={DIM} />
        <Label x={1545} y={694} text="of high-dimensional data." size={22} color={DIM} />
      </g>
    </g>
  );
};

/* two spaces */
const Model: SceneComp = ({ t, data }) => {
  const gridX = 200, gridY = 280, cell = 86;
  const plot = makePlot({ x: 1080, y: 250, w: 720, h: 520 }, { xmin: -1.2, xmax: 1.2, ymin: -0.2, ymax: 1.2 });
  const p = P(t, 1.0, 4.0, lin);
  const snap = snapAt(data.snapshots, 0.85 * clamp01(t / 20));
  const mapIn = P(t, 0.3, 1.1);
  const featIn = P(t, 6.2, 7.2);
  return (
    <g>
      <Label x={420} y={234} text="Map space: fixed grid" size={27} color={INK} weight={700} opacity={mapIn} />
      <g opacity={mapIn}>
        <MapGrid5 x={gridX} y={gridY} cell={cell} labels />
      </g>
      <Label x={420} y={790} text="cell index j = (row, column)" size={24} color={TEAL} weight={700} opacity={P(t, 1.2, 2.0)} />
      <Label x={420} y={826} text="neighbours are fixed grid cells" size={23} color={DIM} opacity={P(t, 3.0, 3.8)} />
      <Label x={420} y={864} text="map coordinates never move" size={24} color={CORAL} weight={700} opacity={P(t, 9.0, 9.8)} />
      <Label x={1440} y={234} text="Feature space: prototypes m_k ∈ ℝ²" size={27} color={INK} weight={700} opacity={featIn} />
      <g opacity={featIn}>
        <PlotPanel plot={plot} labels />
        <VCloud plot={plot} X={data.X} opacity={0.32} n={Math.ceil(150 * p)} />
        <VChain plot={plot} M={snap.M} r={7} />
        <Label x={plot.X(0.62)} y={plot.Y(0.14)} text="prototype vectors" size={22} color={CORAL} weight={700} anchor="start" />
      </g>
      <Label x={1440} y={806} text="one prototype per cell · these vectors change during training" size={22} color={DIM} opacity={P(t, 11.0, 12.0)} />
    </g>
  );
};

/* BMU */
const Bmu: SceneComp = ({ t, data }) => {
  const step = data.steps[0];
  const plot = makePlot({ x: 1000, y: 250, w: 820, h: 500 }, DOM);
  const x: number[] = step.x, j: number = step.j, M: number[][] = step.M_before;
  const xIn = P(t, 0.4, 1.2), allIn = P(t, 3.0, 4.0), bmuIn = P(t, 10.0, 11.0), eqIn = P(t, 16.0, 17.0);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <MapGrid5 x={110} y={270} cell={86} opacity={P(t, 0.3, 1.1)} winner={bmuIn > 0 ? 12 : null} pulse={pulse} labels={false} />
      <Label x={370} y={236} text="Every cell compares its prototype with x" size={25} color={INK} weight={700} />
      <g opacity={P(t, 3.0, 4.0)}>
        <Eq name="bmu_2" x={370} y={724} height={62} anchor="middle" />
      </g>
      <Label x={370} y={832} text="j* is the cell with the smallest feature-space distance" size={22} color={DIM} opacity={bmuIn} />
      <g opacity={eqIn}>
        <Chip x={370} y={868} text={`this example: winner cell j* = ${j}`} color={CORAL} fontSize={22} />
      </g>
      <PlotPanel plot={plot} labels />
      <VCloud plot={plot} X={data.X} opacity={0.35} />
      <VChain plot={plot} M={M} r={7} ring={bmuIn > 0 ? j : null} pulse={pulse} />
      <g opacity={xIn}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={13} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 20} y={plot.Y(x[1]) - 14} text="x" size={26} color={BLUE} weight={700} anchor="start" />
      </g>
      <g opacity={allIn}>
        {M.map((p, i) => (
          <line key={i} x1={plot.X(x[0])} y1={plot.Y(x[1])} x2={plot.X(p[0])} y2={plot.Y(p[1])}
            stroke={i === j ? CORAL : DIM} strokeOpacity={i === j ? 0.85 : 0.18} strokeWidth={i === j ? 3 : 1} />
        ))}
      </g>
    </g>
  );
};

/* update */
const Update: SceneComp = ({ t, data }) => {
  const step = data.steps[0];
  const plot = makePlot({ x: 960, y: 400, w: 870, h: 380 }, DOM);
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const j: number = step.j, nbrs: number[] = step.neighbours, x: number[] = step.x;
  const moveP = P(t, 22.0, 27.0, easeInOut);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const eqStage = t < 7 ? 1 : t < 13 ? 2 : t < 19 ? 3 : 4;
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <Eq name={`update_${eqStage}`} x={960} y={208} height={74} anchor="middle" opacity={P(t, 0.4, 1.2)} />
      <Label x={960} y={330} text="ε moves every selected prototype · h weights map neighbours" size={24} color={DIM} />
      <g opacity={P(t, 5.0, 5.8)}>
        <rect x={60} y={370} width={820} height={260} rx={14} fill={PANEL} fillOpacity={0.75} stroke={INK} strokeOpacity={0.12} />
        <Eq name="hard_update" x={470} y={390} height={100} anchor="middle" />
        <Chip x={470} y={560} text="all cells within map distance r get weight 1" color={TEAL} fontSize={23} />
      </g>
      <g opacity={P(t, 15.0, 16.0)}>
        <rect x={60} y={660} width={820} height={200} rx={14} fill={PANEL} fillOpacity={0.75} stroke={INK} strokeOpacity={0.12} />
        <Label x={470} y={704} text={`step t = ${step.t}: winner j = ${j}, ${nbrs.length} nodes update`} size={23} color={INK} weight={700} />
        <Label x={470} y={748} text={`ε(t) = ${step.eps.toFixed(2)}   ·   r(t) = ${step.r.toFixed(2)} cells`} size={23} color={TEAL} mono />
        <Label x={470} y={790} text="nodes outside the radius keep their weights" size={22} color={DIM} />
        <Label x={470} y={830} text="winner moves most; others use the same ε" size={22} color={DIM} />
      </g>
      <PlotPanel plot={plot} labels={false} opacity={P(t, 3.0, 4.0)} />
      <g opacity={P(t, 3.0, 4.0)}>
        <VCloud plot={plot} X={data.X} opacity={0.32} />
        {nbrs.map((i) => {
          const p0 = mb[i], p1 = ma[i];
          if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.003) return null;
          return (
            <line key={i} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
              stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.4 : 2.4} opacity={P(t, 21.0, 22.0)} />
          );
        })}
        <VChain plot={plot} M={M} r={6.5} ring={j} pulse={pulse} selected={nbrs.filter((i) => i !== j)} />
        <g opacity={P(t, 21.0, 22.0)}>
          <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={11} fill={BLUE} stroke={INK} strokeWidth={2} />
          <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 12} text="x" size={23} color={BLUE} weight={700} anchor="start" />
        </g>
      </g>
      <Label x={1395} y={830} text="selected nodes move toward x; others stay fixed" size={23} color={DIM} opacity={P(t, 23.0, 24.0)} />
    </g>
  );
};

/* schedules */
const Schedules: SceneComp = ({ t }) => {
  const x0 = 1120, W = 640, h = 170;
  const line = (x: number) => x;
  return (
    <g>
      <g opacity={P(t, 0.4, 1.2)}>
        <rect x={60} y={250} width={880} height={600} rx={16} fill={PANEL} fillOpacity={0.72} stroke={INK} strokeOpacity={0.12} />
        <Eq name="hard_sched" x={500} y={290} height={150} anchor="middle" />
        <Label x={500} y={530} text="total = epochs × number of observations" size={24} color={DIM} />
        <Label x={500} y={584} text="denominator total − 1" size={24} color={TEAL} weight={700} />
        <Label x={500} y={630} text="makes r reach 0 on the last update" size={24} color={TEAL} weight={700} />
        <Label x={500} y={712} text="broad cooperation early" size={25} color={CORAL} weight={700} />
        <Label x={500} y={756} text="→ local refinement late" size={25} color={CORAL} weight={700} />
      </g>
      <g opacity={P(t, 1.5, 2.5)}>
        <text x={x0} y={280} fontFamily={MONO} fontSize={23} fill={CORAL}>ε(t) = 1 − t/total</text>
        <line x1={x0} y1={320} x2={x0} y2={320 + h} stroke={INK} strokeOpacity={0.3} strokeWidth={1.6} />
        <line x1={x0} y1={320 + h} x2={x0 + W} y2={320 + h} stroke={INK} strokeOpacity={0.3} strokeWidth={1.6} />
        <line x1={x0} y1={320} x2={x0 + W} y2={320 + h} stroke={CORAL} strokeWidth={4.5} />
        <text x={x0} y={320 + h + 36} fontFamily={MONO} fontSize={21} fill={DIM}>0</text>
        <text x={x0 + W} y={320 + h + 36} textAnchor="end" fontFamily={MONO} fontSize={21} fill={DIM}>total</text>
        <text x={x0} y={320 + h + 78} fontFamily={SANS} fontSize={22} fill={DIM}>one inner iteration = one step t</text>
      </g>
      <g opacity={P(t, 5.0, 6.0)}>
        <text x={x0} y={520} fontFamily={MONO} fontSize={23} fill={TEAL}>r(t) = R₀ (1 − t/(total−1))</text>
        <line x1={x0} y1={560} x2={x0} y2={560 + h} stroke={INK} strokeOpacity={0.3} strokeWidth={1.6} />
        <line x1={x0} y1={560 + h} x2={x0 + W} y2={560 + h} stroke={INK} strokeOpacity={0.3} strokeWidth={1.6} />
        <line x1={x0} y1={560} x2={x0 + W} y2={560 + h} stroke={TEAL} strokeWidth={4.5} />
        <text x={x0} y={560 + h + 36} fontFamily={MONO} fontSize={21} fill={DIM}>0</text>
        <text x={x0 + W} y={560 + h + 36} textAnchor="end" fontFamily={MONO} fontSize={21} fill={DIM}>total − 1</text>
        <text x={x0} y={560 + h + 78} fontFamily={SANS} fontSize={22} fill={DIM}>radius shrinks from R₀ to 0</text>
      </g>
    </g>
  );
};

/* V data */
const VData: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 420, y: 245, w: 1080, h: 540 }, { xmin: -1.2, xmax: 1.2, ymin: -0.15, ymax: 1.15 });
  const nPts = Math.ceil(150 * P(t, 0.4, 3.4, lin));
  return (
    <g>
      <Eq name="v_data" x={960} y={832} height={44} anchor="middle" opacity={P(t, 8.0, 9.0)} />
      <PlotPanel plot={plot} labels />
      <VCloud plot={plot} X={data.X} n={nPts} opacity={0.72} />
      <g opacity={P(t, 1.6, 2.4)}>
        <circle cx={plot.X(0)} cy={plot.Y(0)} r={9} fill="none" stroke={CORAL} strokeWidth={3} />
        <Label x={plot.X(-0.62)} y={plot.Y(-0.1)} text="vertex at the bottom" size={24} color={CORAL} weight={700} anchor="end" />
      </g>
      <g opacity={P(t, 4.0, 4.8)}>
        <Label x={plot.X(0.92)} y={plot.Y(0.16)} text="right arm (side = +1)" size={21} color={TEAL} weight={700} anchor="end" />
        <Label x={plot.X(-0.92)} y={plot.Y(0.16)} text="left arm (side = −1)" size={21} color={TEAL} weight={700} anchor="start" />
      </g>
      <g opacity={P(t, 12.0, 13.0)}>
        <Chip x={960} y={216} text="150 unlabeled observations · no arm labels are given" color={TEAL} fontSize={22} />
      </g>
    </g>
  );
};

/* V setup */
const VSetup: SceneComp = ({ t, data }) => {
  const n = data.node.length as number;
  const mapX0 = 130, mapX1 = 870, mapY = 300;
  const mx = (i: number) => mapX0 + (i / (n - 1)) * (mapX1 - mapX0);
  const plot = makePlot({ x: 1000, y: 430, w: 800, h: 380 }, DOM);
  const mapOp = P(t, 0.3, 1.2);
  const featOp = P(t, 8.0, 8.8);
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  return (
    <g>
      <Label x={500} y={232} text="Map space: node_v — 1-D chain of 11 nodes" size={26} color={INK} weight={700} opacity={mapOp} />
      <g opacity={mapOp}>
        {Array.from({ length: n - 1 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={mapY} x2={mx(i + 1)} y2={mapY} stroke={INK} strokeOpacity={0.35} strokeWidth={2} />
        ))}
        {Array.from({ length: n }).map((_, i) => (
          <circle key={i} cx={mx(i)} cy={mapY} r={i === 4 ? 14 : 10}
            fill={i === 4 ? CORAL : i === 3 || i === 5 ? "#7FA9B0" : chainColor(i, n)} stroke={INK} strokeWidth={1.5} />
        ))}
        <text x={mx(0)} y={mapY + 34} textAnchor="start" fontFamily={MONO} fontSize={18} fill={DIM}>0</text>
        <text x={mx(n - 1)} y={mapY + 34} textAnchor="end" fontFamily={MONO} fontSize={18} fill={DIM}>{n - 1}</text>
        <Label x={500} y={392} text="node 4 and its map neighbours 3 and 5" size={22} color={DIM} opacity={P(t, 4.5, 5.3)} />
      </g>
      <g opacity={featOp}>
        <Label x={1400} y={232} text="Feature space: data Xv and initial chain M0_v" size={25} color={INK} weight={700} />
        <PlotPanel plot={plot} labels={false} />
        <VCloud plot={plot} X={data.X} opacity={0.4} />
        <VChain plot={plot} M={data.M0} r={6.5} ring={null} />
      </g>
      <Label x={1400} y={852} text="M0_v is horizontal at x₂ = 0.5: x₁ from −0.5 to 0.5" size={22} color={CORAL} weight={700} opacity={P(t, 12.0, 13.0)} />
      <Label x={500} y={780} text="M0_v = (linspace(0, 1, 11) − 0.5, 0.5) in feature space" size={21} color={TEAL} mono opacity={P(t, 13.0, 14.0)} />
      <Label x={500} y={830} text="map order is fixed · feature positions are free to bend" size={23} color={DIM} opacity={P(t, 17.0, 18.0)} />
    </g>
  );
};

/* one V step */
const VStep: SceneComp = ({ t, data }) => {
  const step = data.steps[0];
  const plot = makePlot({ x: 60, y: 250, w: 800, h: 540 }, DOM);
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const j: number = step.j, nbrs: number[] = step.neighbours, x: number[] = step.x;
  const moveP = P(t, 11.0, 17.0, easeInOut);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} opacity={0.4} />
      {nbrs.map((i) => {
        const p0 = mb[i], p1 = ma[i];
        if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.003) return null;
        return (
          <line key={i} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
            stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.4 : 2.4} opacity={P(t, 9.5, 10.5)} />
        );
      })}
      <VChain plot={plot} M={M} r={6.5} ring={P(t, 6.0, 6.8) > 0 ? j : null} pulse={pulse}
        selected={P(t, 8.0, 8.8) > 0 ? nbrs.filter((i) => i !== j) : []} />
      <g opacity={P(t, 1.0, 1.8)}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={12} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 18} y={plot.Y(x[1]) - 12} text="sampled x" size={24} color={BLUE} weight={700} anchor="start" />
      </g>
      <rect x={920} y={240} width={940} height={270} rx={16} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
      <Eq name="hard_update" x={1390} y={262} height={116} anchor="middle" />
      <g opacity={P(t, 2.5, 3.3)}>
        <Label x={1390} y={418} text={`step t = ${step.t} (early in training): epoch ${step.epoch}`} size={24} color={INK} weight={700} />
        <Label x={1390} y={462} text={`winner j = ${j} · inside radius r: ${nbrs.length} nodes`} size={23} color={CORAL} mono />
      </g>
      <g opacity={P(t, 8.0, 8.8)}>
        <Gauge x={990} y={560} w={800} label="ε(t)" value={step.eps.toFixed(2)} frac={step.eps} color={CORAL} />
        <Gauge x={990} y={640} w={800} label="r(t)" value={`${step.r.toFixed(2)} cells`} frac={step.r / 2} color={TEAL} />
        <Label x={1390} y={770} text="all selected nodes update together · non-selected nodes stay fixed" size={23} color={DIM} />
        <Label x={1390} y={820} text="winner moves most because ε is close to 1 at this early step" size={22} color={DIM} opacity={P(t, 22.0, 23.0)} />
      </g>
    </g>
  );
};

/* training */
const VTraining: SceneComp = ({ t, data }) => {
  const p = P(t, 1.0, 36.0, lin);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 70, y: 250, w: 850, h: 520 }, DOM);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} opacity={0.36} />
      <VChain plot={plot} M={snap.M} r={6.5} />
      <Label x={495} y={232} text="Feature space: chain during training (actual snapshots)" size={24} color={INK} weight={700} />
      <Label x={495} y={812} text={`step t = ${snap.t} / ${data.total}   ·   epoch ${snap.epoch} / ${data.epochs}`} size={23} color={DIM} mono />
      <rect x={990} y={250} width={860} height={430} rx={16} fill={PANEL} fillOpacity={0.75} stroke={INK} strokeOpacity={0.12} />
      <Label x={1420} y={300} text="progress through training" size={25} color={INK} weight={700} />
      <rect x={1040} y={330} width={760} height={18} rx={9} fill="#E4DED1" />
      <rect x={1040} y={330} width={760 * p} height={18} rx={9} fill={CORAL} />
      {[0, 10, 20, 30, 39].map((ep) => (
        <text key={ep} x={1040 + 760 * (ep / 39)} y={378} textAnchor="middle" fontFamily={MONO} fontSize={19} fill={DIM}>ep {ep}</text>
      ))}
      <g>
        <Gauge x={1040} y={470} w={740} label="ε(t)" value={snap.eps.toFixed(2)} frac={snap.eps} color={CORAL} />
        <Gauge x={1040} y={570} w={740} label="r(t)" value={`${snap.r.toFixed(2)} cells`} frac={snap.r / 2} color={TEAL} />
      </g>
      <Label x={1420} y={720} text="early: broad neighbourhood opens the chain into two branches" size={22} color={DIM} opacity={P(t, 9.0, 10.0)} />
      <Label x={1420} y={764} text="late: small radius settles each branch on an arm" size={22} color={DIM} opacity={P(t, 24.0, 25.0)} />
      <Label x={1420} y={826} text="neighbour order is encouraged, not mathematically guaranteed" size={22} color={TEAL} weight={700} opacity={P(t, 33.0, 34.0)} />
    </g>
  );
};

/* result */
const VResult: SceneComp = ({ t, data }) => {
  const mid = data.snapshots.find((s: any) => s.epoch === 20) ?? data.snapshots[Math.floor(data.snapshots.length / 2)];
  const panels = [
    { M: data.M0, title: "initial", note: "horizontal chain at x₂ = 0.5" },
    { M: mid.M, title: `after epoch ${mid.epoch}`, note: "chain bends to the V" },
    { M: data.final, title: "after training", note: "clean V · order kept" },
  ];
  const dom = { xmin: -1.2, xmax: 1.2, ymin: -0.15, ymax: 1.15 };
  return (
    <g>
      {panels.map((panel, i) => {
        const plot = makePlot({ x: 58 + i * 610, y: 320, w: 555, h: 380 }, dom);
        const op = P(t, 0.4 + i * 0.9, 1.3 + i * 0.9);
        return (
          <g key={i} opacity={op}>
            <Label x={335 + i * 610} y={262} text={panel.title} size={27} color={INK} weight={700} />
            <PlotPanel plot={plot} labels={false} />
            <VCloud plot={plot} X={data.X} opacity={0.32} />
            <VChain plot={plot} M={panel.M} r={6} />
            <Label x={335 + i * 610} y={742} text={panel.note} size={22} color={i === 2 ? CORAL : DIM} weight={i === 2 ? 700 : 400} />
          </g>
        );
      })}
      <Label x={960} y={806} text="The chain follows the V and keeps its eleven nodes in order." size={25} color={INK} weight={700} opacity={P(t, 8.0, 9.0)} />
      <Label x={960} y={850} text="SOM encourages neighbourhood preservation; it does not guarantee a distortion-free map." size={23} color={TEAL} opacity={P(t, 14.0, 15.0)} />
    </g>
  );
};

/* optional second run with a different random visit order */
const VCompare: SceneComp = ({ t, data }) => {
  const dom = { xmin: -1.2, xmax: 1.2, ymin: -0.15, ymax: 1.15 };
  const panels = [
    { x: 80, M: data.final, title: "Main run", note: "clean bend into the V" },
    { x: 1000, M: data.alt_final, title: "Another run: different random visit order", note: "twist and fold near the vertex" },
  ];
  return (
    <g>
      {panels.map((panel, i) => {
        const plot = makePlot({ x: panel.x, y: 330, w: 840, h: 390 }, dom);
        const cx = panel.x + 420;
        const op = P(t, 0.4 + i * 1.2, 1.4 + i * 1.2);
        return (
          <g key={i} opacity={op}>
            <Label x={cx} y={268} text={panel.title} size={i === 0 ? 27 : 25} color={INK} weight={700} />
            <PlotPanel plot={plot} labels={false} />
            <VCloud plot={plot} X={data.X} opacity={0.32} />
            <VChain plot={plot} M={panel.M} r={6} />
            {i === 1 ? (
              <g opacity={P(t, 7.0, 8.0)}>
                <ellipse cx={plot.X(0.0)} cy={plot.Y(0.18)} rx={105} ry={88}
                  fill="none" stroke={CORAL} strokeWidth={3.2} strokeDasharray="9 7" />
                <Label x={plot.X(0.0) + 120} y={plot.Y(0.10)} text="fold" size={22} color={CORAL} weight={700} anchor="start" />
              </g>
            ) : null}
            <Label x={cx} y={782} text={panel.note} size={23} color={i === 1 ? CORAL : DIM} weight={i === 1 ? 700 : 400} />
          </g>
        );
      })}
      <Label x={960} y={846} text="Same data and algorithm · a different random visit order can fold the chain." size={24} color={TEAL} weight={700} opacity={P(t, 9.0, 10.0)} />
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, intro: Intro, model: Model, bmu: Bmu, update: Update, schedules: Schedules,
  "v-data": VData, "v-setup": VSetup, "v-step": VStep, "v-training": VTraining, "v-result": VResult,
  "v-compare": VCompare,
};
