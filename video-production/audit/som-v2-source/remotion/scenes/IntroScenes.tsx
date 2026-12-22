import React from "react";
import {
  PAPER, PANEL, INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO,
} from "../theme";
import {
  clamp01, lerp, easeOut, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, mixHex, rgbCss, snapAt, Grid12, Plot, Box, Domain,
} from "../lib";
import { SceneComp } from "../VideoFrame";
import vdata from "../data/vdata.json";
import colorData from "../data/color.json";

/* ------------------------------------------------------------ small helpers */
const seg = (t: number, a: number, b: number) => clamp01((t - a) / (b - a));
const edgeList = (node: number[][]) => {
  const out: [number, number][] = [];
  for (let i = 0; i < node.length; i++) {
    for (let j = i + 1; j < node.length; j++) {
      if (Math.abs(node[i][0] - node[j][0]) + Math.abs(node[i][1] - node[j][1]) === 1) out.push([i, j]);
    }
  }
  return out;
};

const Lattice: React.FC<{
  plot: Plot; M: number[][]; node: number[][];
  colorAt: (i: number) => string; r?: number; edgeOpacity?: number;
  stroke?: string; edgeWidth?: number; nodeOpacity?: number; ring?: number | null;
  ringColor?: string;
}> = ({ plot, M, node, colorAt, r = 7, edgeOpacity = 0.45, stroke = INK, edgeWidth = 1.3, nodeOpacity = 1, ring = null, ringColor = CORAL }) => {
  const edges = edgeList(node);
  return (
    <g>
      {edges.map(([i, j], k) => (
        <line key={k} x1={plot.X(M[i][0])} y1={plot.Y(M[i][1])}
          x2={plot.X(M[j][0])} y2={plot.Y(M[j][1])}
          stroke={stroke} strokeOpacity={edgeOpacity} strokeWidth={edgeWidth} />
      ))}
      {M.map((p, i) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={r}
          fill={colorAt(i)} stroke={INK} strokeWidth={1.4} opacity={nodeOpacity} />
      ))}
      {ring !== null && M[ring] ? (
        <circle cx={plot.X(M[ring][0])} cy={plot.Y(M[ring][1])} r={r * 2.2}
          fill="none" stroke={ringColor} strokeWidth={3} />
      ) : null}
    </g>
  );
};

/* map-space 5x5 grid */
const MapGrid5: React.FC<{
  x: number; y: number; cell: number; opacity?: number;
  winner?: number | null; neighbours?: number[]; influence?: number[];
  colorAt?: (i: number) => string; radiusCells?: number; pulse?: number;
  labels?: boolean;
}> = ({ x, y, cell, opacity = 1, winner = null, neighbours = [], influence, colorAt, radiusCells, pulse = 0, labels = false }) => {
  const q = 5;
  const nodes: number[][] = [];
  for (let i = 0; i < q; i++) for (let j = 0; j < q; j++) nodes.push([i, j]);
  const cx = (i: number) => x + nodes[i][1] * cell + cell / 2;
  const cy = (i: number) => y + (q - 1 - nodes[i][0]) * cell + cell / 2;
  return (
    <g opacity={opacity}>
      {influence ? nodes.map((n, i) => (
        <rect key={i} x={x + n[1] * cell + 3} y={y + (q - 1 - n[0]) * cell + 3}
          width={cell - 6} height={cell - 6} rx={6}
          fill={TEAL} fillOpacity={0.34 * clamp01(influence[i])} />
      )) : null}
      {edgeList(nodes).map(([i, j], k) => (
        <line key={k} x1={cx(i)} y1={cy(i)} x2={cx(j)} y2={cy(j)} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
      ))}
      {radiusCells !== undefined ? (
        <circle cx={cx(winner ?? 12)} cy={cy(winner ?? 12)} r={Math.max(radiusCells * cell, 0.001)}
          fill="rgba(47,95,107,0.08)" stroke={TEAL} strokeWidth={2.4} strokeDasharray="8 7" />
      ) : null}
      {nodes.map((n, i) => {
        const isW = winner === i;
        const isN = neighbours.includes(i);
        const fill = isW ? CORAL : isN ? "#7FA9B0" : (colorAt ? colorAt(i) : PANEL);
        const rad = cell * (isW ? 0.19 + 0.025 * pulse : 0.15);
        return (
          <circle key={i} cx={cx(i)} cy={cy(i)} r={rad} fill={fill} stroke={INK} strokeWidth={1.6} />
        );
      })}
      {labels ? nodes.map((n, i) => (
        <text key={i} x={cx(i)} y={y + (q - 1 - n[0]) * cell + cell - 3} textAnchor="middle"
          fontFamily={MONO} fontSize={11} fill={DIM}>{i}</text>
      )) : null}
    </g>
  );
};

/* ------------------------------------------------------------ 1. title */
const Title: SceneComp = ({ t, data }) => {
  const p = 0.42 + 0.48 * clamp01(t / 7.6);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 620, y: 448, w: 680, h: 304 }, { xmin: -0.04, xmax: 1.04, ymin: -0.04, ymax: 1.04 });
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={72} fontWeight={700} fill={INK}>
        Self-Organizing Maps
      </text>
      <text x={960} y={352} textAnchor="middle" fontFamily={SANS} fontSize={29} fill={TEAL}>
        A fixed two-dimensional grid learns an ordered map of the data
      </text>
      <g opacity={P(t, 0.5, 1.3)}>
        {data.X.filter((_: unknown, i: number) => i < Math.ceil(220 * clamp01(t / 1.6))).map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.4} fill={TEAL} opacity={0.45} />
        ))}
        <Lattice plot={plot} M={snap.M} node={data.node} colorAt={(i) => chainColor(i, 25)} r={6.5} edgeOpacity={0.35} />
      </g>
      <text x={960} y={776} textAnchor="middle" fontFamily={SANS} fontSize={19} fill={DIM} opacity={P(t, 1.2, 2.2)}>
        neurons on a fixed grid · their weight vectors move toward the data
      </text>
    </g>
  );
};

/* ------------------------------------------------------------ 2. two spaces */
const Problem: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 100, y: 258, w: 720, h: 495 }, { xmin: -0.05, xmax: 1.05, ymin: -0.05, ymax: 1.05 });
  const nPts = Math.ceil(220 * P(t, 0.3, 4.6));
  const gridOp = P(t, 3.0, 5.6);
  const hiNeigh = seg(t, 10.2, 10.9);
  const labelsIn = P(t, 16.2, 17.0);
  const gx = 1150, gy = 292, gcell = 70;
  const nodes: number[][] = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) nodes.push([i, j]);
  const winner = 12;
  const neigh = [7, 11, 13, 17];
  const cx = (i: number) => gx + nodes[i][1] * gcell + gcell / 2;
  const cy = (i: number) => gy + (4 - nodes[i][0]) * gcell + gcell / 2;
  return (
    <g>
      <Label x={460} y={236} text="Feature space: the data" size={23} color={INK} weight={700} />
      <Label x={1360} y={236} text="Map space: a fixed 5×5 grid" size={23} color={INK} weight={700} />
      <PlotPanel plot={plot} labels={false} />
      {data.X.slice(0, nPts).map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4.2} fill={TEAL} opacity={0.62} />
      ))}
      <g opacity={gridOp}>
        <rect x={gx + 8} y={gy + 8} width={gcell * 5 - 16} height={gcell * 5 - 16} rx={8} fill={PANEL} fillOpacity={0.5} />
        {edgeList(nodes).map(([i, j], k) => {
          const highlight = hiNeigh > 0 && (i === winner || j === winner) && (neigh.includes(i) || neigh.includes(j));
          return (
            <line key={k} x1={cx(i)} y1={cy(i)} x2={cx(j)} y2={cy(j)}
              stroke={highlight ? TEAL : INK} strokeOpacity={highlight ? 0.35 + 0.6 * hiNeigh : 0.35}
              strokeWidth={highlight ? 3 + 1.5 * hiNeigh : 1.8} />
          );
        })}
        {nodes.map((n, i) => (
          <circle key={i} cx={cx(i)} cy={cy(i)} r={i === winner && hiNeigh > 0 ? 17 : 14}
            fill={i === winner && hiNeigh > 0 ? CORAL : neigh.includes(i) && hiNeigh > 0 ? "#8FB4BA" : PANEL}
            stroke={INK} strokeWidth={1.8} />
        ))}
        {hiNeigh > 0 ? (
          <g opacity={hiNeigh}>
            <circle cx={cx(winner)} cy={cy(winner)} r={gcell * 1.35} fill="none" stroke={TEAL}
              strokeWidth={2.6} strokeDasharray="9 7" />
            <Label x={cx(winner)} y={gy - 8} text="fixed neighbours" size={18} color={TEAL} weight={700} />
          </g>
        ) : null}
      </g>
      <Label x={460} y={790 - 16} text="coordinates (x₁, x₂): values live here" size={19} color={DIM} opacity={P(t, 1.0, 2.0)} />
      <Label x={1360} y={790 - 16} text="cell positions (row, column): topology lives here" size={19} color={DIM} opacity={P(t, 4.6, 5.6)} />
      <g opacity={labelsIn}>
        <Label x={940} y={520} text="same" size={19} color={CORAL} weight={700} />
        <Label x={940} y={546} text="entities" size={19} color={CORAL} weight={700} />
        <line x1={853} y1={520} x2={900} y2={520} stroke={CORAL} strokeWidth={2} />
        <line x1={983} y1={520} x2={1030} y2={520} stroke={CORAL} strokeWidth={2} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ 3. weights */
const Weights: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 900, y: 250, w: 760, h: 488 }, { xmin: -0.05, xmax: 1.08, ymin: -0.05, ymax: 1.08 });
  const M: number[][] = data.M0;
  // gentle "flexible sheet" illustration
  const flex = P(t, 15.4, 22.6);
  const Mflex = M.map((p: number[], i: number) => {
    const row = Math.floor(i / 5), col = i % 5;
    return [
      p[0] + 0.03 * flex * Math.sin(Math.PI * row / 2) * (col - 2) * 0.4,
      p[1] + 0.055 * flex * Math.sin(Math.PI * (col / 4)) + 0.025 * flex * Math.cos(row),
    ];
  });
  const winner = 12;
  const hi = P(t, 6.2, 7.2);
  const gx = 170, gy = 268, cell = 78;
  const nodes: number[][] = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) nodes.push([i, j]);
  const cx = (i: number) => gx + nodes[i][1] * cell + cell / 2;
  const cy = (i: number) => gy + (4 - nodes[i][0]) * cell + cell / 2;
  const wp = Mflex[winner];
  return (
    <g>
      <Label x={365} y={238} text="Map space: fixed grid coordinates" size={22} color={INK} weight={700} />
      <Label x={1310} y={222} text="Feature space: weight vectors wᵢ" size={22} color={INK} weight={700} />
      <g opacity={P(t, 0.3, 1.2)}>
        {edgeList(nodes).map(([i, j], k) => {
          const isHi = (i === winner || j === winner) && (i === winner || j === winner) &&
            Math.abs(nodes[i][0] - nodes[j][0]) + Math.abs(nodes[i][1] - nodes[j][1]) === 1;
          return (
            <line key={k} x1={cx(i)} y1={cy(i)} x2={cx(j)} y2={cy(j)}
              stroke={isHi ? CORAL : INK} strokeOpacity={isHi ? 0.5 + 0.4 * hi : 0.3} strokeWidth={isHi ? 2.6 : 1.5} />
          );
        })}
        {nodes.map((n, i) => (
          <circle key={i} cx={cx(i)} cy={cy(i)} r={i === winner ? 16 : 10}
            fill={i === winner ? CORAL : PANEL} stroke={INK} strokeWidth={1.7} opacity={i === winner ? 1 : Math.max(hi > 0 ? 0.5 : 1, 0)} />
        ))}
      </g>
      <g opacity={P(t, 0.6, 1.6)}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.filter((_: unknown, i: number) => i % 3 === 0).map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3} fill={TEAL} opacity={0.22} />
        ))}
        <Lattice plot={plot} M={Mflex} node={data.node}
          colorAt={(i) => (i === winner ? CORAL : PANEL)} r={9}
          edgeOpacity={0.42} edgeWidth={1.5} ring={hi > 0.2 ? winner : null} ringColor={CORAL} />
      </g>
      <g opacity={hi}>
        <path d={`M ${cx(winner) + 18} ${cy(winner)} C 660 420, 820 470, ${plot.X(wp[0]) - 16} ${plot.Y(wp[1])}`}
          fill="none" stroke={CORAL} strokeWidth={2.4} strokeDasharray="8 6" />
        <Label x={cx(winner) + 22} y={cy(winner) - 18} text="cell i" size={20} color={CORAL} weight={700} anchor="start" />
        <Chip x={1310} y={320} text="wᵢ = (x₁, x₂) ∈ ℝ²" color={CORAL} opacity={hi} fontSize={20} />
      </g>
      <Label x={365} y={748} text="these coordinates never change" size={19} color={TEAL} opacity={P(t, 11.2, 12.0)} />
      <Label x={1310} y={762} text="these vectors move during training" size={19} color={CORAL} opacity={P(t, 11.2, 12.0)} />
      <Label x={920} y={774} text="a flexible sheet: grid order stays fixed while weights adapt to the data" size={18} color={DIM} opacity={P(t, 17.2, 18.4)} />
    </g>
  );
};

/* ------------------------------------------------------------ 4. BMU */
const Bmu: SceneComp = ({ t, data }) => {
  const plot = makePlot({ x: 75, y: 230, w: 950, h: 530 }, { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 });
  const M: number[][] = data.M0;
  const x = [0.40, 0.95];
  const dists = M.map((p: number[]) => Math.hypot(p[0] - x[0], p[1] - x[1]));
  let winner = 0;
  dists.forEach((d: number, i: number) => { if (d < dists[winner]) winner = i; });
  const tX = P(t, 0.6, 1.3);
  const tBmu = P(t, 5.8, 6.7);
  const tLines = P(t, 8.6, 10.0);
  const tNeigh = P(t, 18.2, 19.2);
  const pulse = 0.5 + 0.5 * Math.sin(t * 4.2);
  const neighbors = data.node.map((n: number[], i: number) =>
    Math.hypot(n[0] - data.node[winner][0], n[1] - data.node[winner][1]) <= 1.05 ? i : -1
  ).filter((i: number) => i >= 0 && i !== winner);
  const wx = plot.X(x[0]), wy = plot.Y(x[1]);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.6} fill={TEAL} opacity={0.34} />
      ))}
      <Lattice plot={plot} M={M} node={data.node}
        colorAt={(i) => (i === winner && tBmu > 0 ? CORAL : tNeigh > 0 && neighbors.includes(i) ? "#7FA9B0" : PANEL)}
        r={8.5} edgeOpacity={0.42} edgeWidth={1.5}
        ring={winner && tBmu > 0 ? winner : null} ringColor={CORAL} />
      {/* all distance lines */}
      <g opacity={tLines}>
        {M.map((p: number[], i: number) => (
          <line key={i} x1={wx} y1={wy} x2={plot.X(p[0])} y2={plot.Y(p[1])}
            stroke={i === winner ? CORAL : DIM} strokeOpacity={i === winner ? 0.9 : 0.22}
            strokeWidth={i === winner ? 3 : 1.1} />
        ))}

      </g>
      {/* input x */}
      <g opacity={tX}>
        <circle cx={wx} cy={wy} r={16} fill={BLUE} stroke={INK} strokeWidth={2} />
        <circle cx={wx} cy={wy} r={11} fill="none" stroke={PANEL} strokeWidth={2} />
        <Label x={wx + 24} y={wy + 8} text="input x" size={22} color={BLUE} weight={700} anchor="start" />
      </g>
      {/* BMU label */}
      <g opacity={tBmu}>
        <circle cx={plot.X(M[winner][0])} cy={plot.Y(M[winner][1])} r={22 + 5 * pulse}
          fill="none" stroke={CORAL} strokeWidth={2.6} strokeDasharray="6 5" />
        <Chip x={plot.X(M[winner][0])} y={plot.Y(M[winner][1]) + 52} text="BMU (j*)" color={CORAL} opacity={tBmu} fontSize={20} />
      </g>
      {/* right column: equation + mini map */}
      <g opacity={P(t, 0.2, 0.8)}>
        <rect x={1080} y={230} width={760} height={530} rx={16} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.1} />
      </g>
      <Eq name={t >= 7.3 ? "bmu_2" : "bmu_1"} x={1460} y={266} height={44} opacity={P(t, 1.6, 2.4)} />
      <Label x={1460} y={356} text="the BMU is the neuron closest to x in feature space" size={19} color={DIM} opacity={P(t, 6.0, 6.9)} />
      <MapGrid5 x={1280} y={420} cell={56} opacity={P(t, 2.4, 3.4)}
        winner={tBmu > 0 ? winner : null}
        neighbours={tNeigh > 0 ? neighbors : []}
        radiusCells={tNeigh > 0 ? 1.25 : undefined}
        pulse={tBmu > 0 ? pulse : 0}
        colorAt={(i) => (tBmu > 0 && i === winner ? CORAL : tNeigh > 0 && neighbors.includes(i) ? "#7FA9B0" : PANEL)} />
      <Label x={1460} y={742} text="map view: winner and its grid neighbours" size={18} color={DIM} opacity={tNeigh} />
    </g>
  );
};

/* ------------------------------------------------------------ 5. update rule */
const Update: SceneComp = ({ t, data }) => {
  const step = data.steps[6]; // mid-training step: t=2500, eps=0.675, r=1.756
  const plot = makePlot({ x: 65, y: 228, w: 825, h: 530 }, { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 });
  const mb: number[][] = step.M_before;
  const ma: number[][] = step.M_after;
  const j: number = step.j;
  const nbrs: number[] = step.neighbours;
  const x: number[] = step.x;
  const nodes: number[][] = data.node;
  const move = P(t, 25.2, 29.0, easeInOut);
  const showX = P(t, 0.8, 1.5);
  const hiN = P(t, 0.5, 1.6);
  const pulse = 0.5 + 0.5 * Math.sin(t * 4);
  // neighbourhood influence by map distance
  const md = nodes.map((n: number[]) => Math.hypot(n[0] - nodes[j][0], n[1] - nodes[j][1]));
  const infl = md.map((d: number) => (d <= step.r + 1e-9 ? Math.max(0.25, 1 - d / (step.r + 0.01)) : 0));
  const highAlpha = P(t, 11.6, 12.6);
  const highH = P(t, 18.2, 19.2);
  const highBracket = P(t, 24.0, 25.0);
  const eqName = t >= 30.8 ? "update_5" : t >= 24.0 ? "update_4" : t >= 18.2 ? "update_3" : t >= 11.6 ? "update_2" : "update_1";
  const eqOp = P(t, 6.4, 7.2);
  // arrows from old positions toward x
  const arrowP = P(t, 26.2, 29.2);
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.2} fill={TEAL} opacity={0.25} />
      ))}
      {/* x */}
      <g opacity={showX}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={15} fill={BLUE} stroke={INK} strokeWidth={2} />
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={10} fill="none" stroke={PANEL} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 22} y={plot.Y(x[1]) - 20} text="x" size={23} color={BLUE} weight={700} anchor="start" />
      </g>
      {/* arrows for movement */}
      {nbrs.map((i) => {
        const p0 = mb[i], p1 = ma[i];
        if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.004) return null;
        return (
          <line key={`ar${i}`} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
            stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.2 : 2.2} opacity={arrowP} />
        );
      })}
      {/* lattice */}
      <Lattice plot={plot} M={mb.map((p: number[], i: number) => [lerp(p[0], ma[i][0], move), lerp(p[1], ma[i][1], move)])}
        node={nodes}
        colorAt={(i) => {
          if (i === j) return CORAL;
          if (nbrs.includes(i)) return mixHex("#7FA9B0", GOLD, move);
          return PANEL;
        }}
        r={7.5} edgeOpacity={0.4} edgeWidth={1.4}
        ring={j} ringColor={CORAL} />
      <Label x={450} y={770} text="winner: largest move   ·   neighbours: smaller move (proportional to h)" size={19} color={DIM} opacity={P(t, 30.8, 31.6)} />
      {/* equation */}
      <g opacity={eqOp}>
        <rect x={920} y={230} width={925} height={130} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.1} />
      </g>
      <Eq name={eqName} x={1390} y={266} height={54} opacity={eqOp} />
      <Label x={1390} y={346} text="SOM update rule" size={17} color={DIM} opacity={eqOp} />
      {/* influence chips */}
      <g opacity={highAlpha}>
        <Chip x={1210} y={420} text="α(t): learning rate (step size)" color={CORAL} opacity={highAlpha} />
      </g>
      <g opacity={highH}>
        <Chip x={1210} y={470} text="h_ci(t): neighbourhood influence" color={TEAL} opacity={highH} />
      </g>
      <g opacity={highBracket}>
        <Chip x={1550} y={420} text="x(t) − wᵢ(t): direction toward x" color={INK} opacity={highBracket} />
      </g>
      {/* mini map-space grid with influence */}
      <MapGrid5 x={1480} y={505} cell={46} opacity={P(t, 2.2, 3.2)}
        winner={j} neighbours={nbrs}
        influence={hiN > 0 ? infl : undefined}
        radiusCells={1.2 + 0.45 * P(t, 0.6, 2.2)}
        pulse={pulse}
        colorAt={(i) => (i === j ? CORAL : nbrs.includes(i) ? "#7FA9B0" : PANEL)} />
      <Label x={1595} y={772} text="neighbourhood on the grid" size={17} color={DIM} opacity={hiN} />
      <Label x={1030} y={740} text={`r = ${step.r.toFixed(2)}`} size={19} color={TEAL} anchor="start" opacity={showX} mono />
      <Label x={1180} y={740} text={`α = ${step.eps.toFixed(2)}`} size={19} color={CORAL} anchor="start" opacity={showX} mono />
      <Label x={1030} y={772} text="values from this actual training step" size={16} color={DIM} anchor="start" opacity={showX} />
    </g>
  );
};

/* ------------------------------------------------------------ 6. schedules */
const Schedules: SceneComp = ({ t }) => {
  const p = clamp01((t - 0.4) / 20);
  const cx0 = 120, cx1 = 740, cw = cx1 - cx0;
  const topY = 270, botY = 540, ch = 170;
  const X = (u: number) => cx0 + u * cw;
  const Yt = (v: number) => topY + ch - v * ch;
  const Yb = (v: number) => botY + ch - v * ch;
  const rad = 2.35 * (1 - p);
  const nodes: number[][] = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) nodes.push([i, j]);
  const infl = nodes.map((n) => {
    const d = Math.hypot(n[0] - 2, n[1] - 2);
    return d <= rad + 1e-9 ? Math.max(0.2, 1 - d / (rad + 0.01)) : 0;
  });
  const onlyWinner = rad < 0.7;
  return (
    <g>
      <Label x={430} y={238} text="decay during training (progress 0 → 1)" size={21} color={INK} weight={700} />
      <rect x={cx0} y={topY} width={cw} height={ch} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.12} />
      <rect x={cx0} y={botY} width={cw} height={ch} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.12} />
      <line x1={X(0)} y1={Yt(1)} x2={X(1)} y2={Yt(0)} stroke={CORAL} strokeWidth={3.2} />
      <line x1={X(0)} y1={Yb(1)} x2={X(1)} y2={Yb(0)} stroke={TEAL} strokeWidth={3.2} />
      <line x1={X(0)} y1={Yt(0)} x2={X(1)} y2={Yt(0)} stroke={INK} strokeOpacity={0.35} />
      <line x1={X(0)} y1={Yb(0)} x2={X(1)} y2={Yb(0)} stroke={INK} strokeOpacity={0.35} />
      <circle cx={X(p)} cy={Yt(1 - p)} r={9} fill={CORAL} stroke={INK} strokeWidth={1.4} />
      <circle cx={X(p)} cy={Yb(1 - p)} r={9} fill={TEAL} stroke={INK} strokeWidth={1.4} />
      <Label x={cx0 + 10} y={Yt(1) + 20} text="1" size={16} color={DIM} anchor="start" mono />
      <Label x={cx0 + 10} y={Yt(0) - 8} text="0" size={16} color={DIM} anchor="start" mono />
      <Label x={cx0 + 10} y={Yb(1) + 20} text="R₀" size={16} color={DIM} anchor="start" mono />
      <Label x={cx0 + 10} y={Yb(0) - 8} text="0" size={16} color={DIM} anchor="start" mono />
      <Label x={cx0 - 14} y={topY + 22} text="α(t)" size={21} color={CORAL} anchor="end" weight={700} />
      <Label x={cx0 - 14} y={botY + 22} text="r(t)" size={21} color={TEAL} anchor="end" weight={700} />
      <Label x={Math.min(X(p) + 16, cx1 - 48)} y={Yt(1 - p) - 12} text={(1 - p).toFixed(2)} size={18} color={CORAL} weight={700} anchor="start" mono />
      <Label x={Math.min(X(p) + 16, cx1 - 48)} y={Yb(1 - p) - 12} text={(rad / 2.35).toFixed(2)} size={18} color={TEAL} weight={700} anchor="start" mono />
      <Label x={X(0.5)} y={topY + ch + 24} text="learning rate: decreases linearly" size={17} color={DIM} />
      <Label x={X(0.5)} y={botY + ch + 24} text="neighbourhood radius: decreases linearly" size={17} color={DIM} />
      {/* equation */}
      <Eq name="schedules" x={1370} y={262} height={94} opacity={P(t, 0.4, 1.2)} />
      {/* grid */}
      <MapGrid5 x={1230} y={420} cell={64} opacity={P(t, 0.4, 1.2)}
        winner={12} neighbours={onlyWinner ? [] : undefined}
        influence={onlyWinner ? undefined : infl}
        radiusCells={Math.max(rad, 0.001)}
        colorAt={(i) => (i === 12 ? CORAL : !onlyWinner && infl[i] > 0 ? "#7FA9B0" : PANEL)} />
      <Label x={1390} y={405} text={onlyWinner ? "radius < grid spacing: only the winner updates" : "cells inside radius r update together"}
        size={18} color={onlyWinner ? GOLD : DIM} weight={onlyWinner ? 700 : 400} />
      <Label x={1390} y={770} text="early: broad cooperation → global ordering   ·   late: local refinement"
        size={18} color={DIM} opacity={P(t, 1.0, 1.8)} />
    </g>
  );
};

/* ------------------------------------------------------------ 7. repeated learning */
const Repeat: SceneComp = ({ t, data }) => {
  const p = clamp01((t - 0.8) / 27.7);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 90, y: 248, w: 820, h: 500 }, { xmin: -0.05, xmax: 1.05, ymin: -0.05, ymax: 1.05 });
  const gx = 1120, gy = 255, cell = 58;
  const nodes: number[][] = [];
  for (let i = 0; i < 5; i++) for (let j = 0; j < 5; j++) nodes.push([i, j]);
  const cx = (i: number) => gx + nodes[i][1] * cell + cell / 2;
  const cy = (i: number) => gy + (4 - nodes[i][0]) * cell + cell / 2;
  return (
    <g>
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.4} fill={TEAL} opacity={0.32} />
      ))}
      <Lattice plot={plot} M={snap.M} node={data.node} colorAt={(i) => chainColor(i, 25)}
        r={7.5} edgeOpacity={0.42} edgeWidth={1.5} />
      <Label x={500} y={236} text="feature space: the weight vectors move" size={21} color={INK} weight={700} />
      <Label x={500} y={774} text={`step t = ${snap.t} / ${data.total}   ·   epoch ${snap.epoch} / ${data.epochs}`}
        size={19} color={DIM} mono />
      <Label x={1350} y={236} text="map space: topology never changes" size={21} color={INK} weight={700} />
      <rect x={gx + 6} y={gy + 6} width={cell * 5 - 12} height={cell * 5 - 12} rx={8} fill={PANEL} fillOpacity={0.5} />
      {edgeList(nodes).map(([i, j], k) => (
        <line key={k} x1={cx(i)} y1={cy(i)} x2={cx(j)} y2={cy(j)} stroke={INK} strokeOpacity={0.3} strokeWidth={1.5} />
      ))}
      {nodes.map((n, i) => (
        <circle key={i} cx={cx(i)} cy={cy(i)} r={10} fill={chainColor(i, 25)} stroke={INK} strokeWidth={1.4} />
      ))}
      <Label x={1350} y={600} text={`α(t) = ${snap.eps.toFixed(2)}`} size={20} color={CORAL} mono anchor="start" />
      <rect x={1360} y={610} width={300} height={12} rx={6} fill={PH} />
      <rect x={1360} y={610} width={300 * snap.eps} height={12} rx={6} fill={CORAL} />
      <Label x={1350} y={648} text={`r(t) = ${snap.r.toFixed(2)}`} size={20} color={TEAL} mono anchor="start" />
      <rect x={1360} y={658} width={300} height={12} rx={6} fill={PH} />
      <rect x={1360} y={658} width={300 * (snap.r / 2.6)} height={12} rx={6} fill={TEAL} />
      <Label x={1350} y={712} text="every state shown comes from the actual training run" size={17} color={DIM} />
      <Label x={1350} y={742} text="the lattice stretches and folds; neighbour links stay" size={17} color={DIM} />
    </g>
  );
};
const PH = "#E4DED1";

/* ------------------------------------------------------------ 8. next preview */
const Next: SceneComp = ({ t, data }) => {
  const vPlot = makePlot({ x: 130, y: 300, w: 740, h: 330 }, { xmin: -1.15, xmax: 1.15, ymin: -0.75, ymax: 1.15 });
  const gridX = 1284, gridY = 294, cell = 23;
  const leftOp = P(t, 0.4, 1.2);
  const rightOp = P(t, 4.0, 4.8);
  const codeOp = P(t, 11.5, 12.3);
  return (
    <g>
      <g opacity={leftOp}>
        <rect x={110} y={250} width={780} height={420} rx={18} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <Label x={500} y={286} text="02 · V-shaped data" size={24} color={CORAL} weight={700} />
        {vdata.X.map((pt: number[], i: number) => (
          <circle key={i} cx={vPlot.X(pt[0])} cy={vPlot.Y(pt[1])} r={3.4} fill={TEAL} opacity={0.5} />
        ))}
        {vdata.final.map((p: number[], i: number) => i < vdata.final.length - 1 ? (
          <line key={i} x1={vPlot.X(p[0])} y1={vPlot.Y(p[1])} x2={vPlot.X(vdata.final[i + 1][0])} y2={vPlot.Y(vdata.final[i + 1][1])}
            stroke={CORAL} strokeWidth={2} opacity={0.8} />
        ) : null)}
        {vdata.final.map((p: number[], i: number) => (
          <circle key={i} cx={vPlot.X(p[0])} cy={vPlot.Y(p[1])} r={5} fill={chainColor(i, 20)} stroke={INK} strokeWidth={1} />
        ))}
        <Label x={500} y={704} text="1-D chain of 20 prototypes adapting to a V-shaped cloud" size={19} color={DIM} />
      </g>
      <g opacity={rightOp}>
        <rect x={1020} y={250} width={790} height={420} rx={18} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <Label x={1415} y={286} text="03 · RGB colours" size={24} color={CORAL} weight={700} />
        <Grid12 M={colorData.final} x={gridX} y={gridY} cell={cell} />
        <Label x={1415} y={704} text="12×12 map of 144 RGB prototypes" size={19} color={DIM} />
      </g>
      <g opacity={codeOp}>
        <rect x={520} y={700} width={880} height={62} rx={14} fill={INK} fillOpacity={0.92} />
        <text x={960} y={739} textAnchor="middle" fontFamily={SANS} fontSize={23} fontWeight={700} fill={PANEL}>
          04 · Understanding the Python implementation
        </text>
      </g>
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, problem: Problem, weights: Weights, bmu: Bmu,
  update: Update, schedules: Schedules, repeat: Repeat, next: Next,
};
