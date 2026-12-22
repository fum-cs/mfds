import React from "react";
import { PAPER, PANEL, INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO } from "../theme";
import {
  clamp01, lerp, easeInOut, P, Eq, Chip, Label, rgbCss, snapAt, Grid12,
} from "../lib";
import { SceneComp } from "../VideoFrame";

/* ------------------------------------------------------------ RGB cube projection */
type Box3 = { x: number; y: number; w: number; h: number };
const cubeProj = (r: number, g: number, b: number, box: Box3) => {
  const s = Math.min(box.h / 1.78, box.w / 2.0);
  const cx = box.x + box.w / 2;
  const cyB = box.y + box.h - 18;
  const px = 0.82 * (r - g);
  const py = -((r + g) * 0.42 + b * 0.85);
  return { x: cx + px * s, y: cyB + py * s };
};
const CUBE_EDGES: [number[], number[]][] = (() => {
  const c = (i: number) => [i & 1, (i >> 1) & 1, (i >> 2) & 1];
  const out: [number[], number[]][] = [];
  for (let i = 0; i < 8; i++) for (let j = i + 1; j < 8; j++) {
    const a = c(i), b = c(j);
    if (Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 1) out.push([a, b]);
  }
  return out;
})();

const Cube: React.FC<{
  box: Box3; points?: number[][]; pointR?: number; pointOpacity?: number;
  opacity?: number; n?: number; axes?: boolean;
}> = ({ box, points = [], pointR = 4, pointOpacity = 0.9, opacity = 1, n, axes = true }) => {
  return (
    <g opacity={opacity}>
      {CUBE_EDGES.map(([a, b], k) => {
        const p = cubeProj(a[0], a[1], a[2], box);
        const q = cubeProj(b[0], b[1], b[2], box);
        return <line key={k} x1={p.x} y1={p.y} x2={q.x} y2={q.y} stroke={INK} strokeOpacity={0.28} strokeWidth={1.6} />;
      })}
      {axes ? (
        <g fontFamily={SANS} fontSize={20} fontWeight={700}>
          <text {...cubeProj(1, 0, 0, box)} x={cubeProj(1, 0, 0, box).x + 16} y={cubeProj(1, 0, 0, box).y + 18} fill={CORAL}>R</text>
          <text {...cubeProj(0, 1, 0, box)} x={cubeProj(0, 1, 0, box).x - 26} y={cubeProj(0, 1, 0, box).y + 18} fill={TEAL}>G</text>
          <text {...cubeProj(0, 0, 1, box)} x={cubeProj(0, 0, 1, box).x - 24} y={cubeProj(0, 0, 1, box).y - 6} fill={BLUE}>B</text>
        </g>
      ) : null}
      {points.slice(0, n ?? points.length).map((p, i) => {
        const q = cubeProj(p[0], p[1], p[2], box);
        return <circle key={i} cx={q.x} cy={q.y} r={pointR} fill={rgbCss(p)} opacity={pointOpacity} stroke="#00000022" strokeWidth={0.6} />;
      })}
    </g>
  );
};

/* ------------------------------------------------------------ title */
const Title: SceneComp = ({ t, data }) => {
  const cell = 24;
  const gx = 960 - (12 * cell) / 2, gy = 440;
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={66} fontWeight={700} fill={INK}>
        SOM for Color Organization
      </text>
      <text x={960} y={350} textAnchor="middle" fontFamily={SANS} fontSize={27} fill={TEAL}>
        A 12×12 map of 144 RGB prototypes organizes 500 random RGB samples
      </text>
      <g opacity={P(t, 0.4, 1.4)}>
        <Grid12 M={data.final} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={960} y={778} text="the ordering of colours is learned, not prescribed" size={20} color={DIM} opacity={P(t, 1.4, 2.4)} />
    </g>
  );
};

/* ------------------------------------------------------------ data */
const Data: SceneComp = ({ t, data }) => {
  const box: Box3 = { x: 130, y: 250, w: 720, h: 520 };
  const nPts = Math.ceil(500 * P(t, 0.4, 3.4));
  const miniOp = P(t, 16.0, 17.0);
  return (
    <g>
      <Label x={490} y={236} text="Feature space: 500 RGB samples in a 3-D cube" size={21} color={INK} weight={700} />
      <Cube box={box} points={data.colours} n={nPts} pointR={4.6} pointOpacity={0.82} opacity={P(t, 0.2, 0.9)} />
      <Label x={490} y={780} text="each dot = one RGB colour (R, G, B) with values in [0, 1]" size={18} color={DIM} opacity={P(t, 1.0, 2.0)} />
      <g opacity={P(t, 0.4, 1.2)}>
        <rect x={930} y={238} width={900} height={525} rx={16} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.1} />
      </g>
      <Eq name="rgb" x={1380} y={268} height={46} opacity={P(t, 1.0, 1.8)} />
      <Label x={1380} y={370} text="500 random RGB samples: colours = points in 3-D feature space" size={20} color={DIM} opacity={P(t, 0.6, 1.4)} />
      <Label x={1380} y={410} text="map: 12 × 12 grid = 144 neurons in a 2-D map space" size={20} color={INK} weight={700} opacity={P(t, 12.6, 13.4)} />
      <Label x={1380} y={450} text="each neuron has its own RGB weight vector mᵢ ∈ [0,1]³" size={20} color={TEAL} opacity={P(t, 16.0, 17.0)} />
      <g opacity={miniOp}>
        <Grid12 M={data.C0} x={1262} y={480} cell={19} />
        <Label x={1380} y={772} text="initial 12×12 grid of random prototype colours C0" size={18} color={DIM} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ initial map */
const Initial: SceneComp = ({ t, data }) => {
  const gx = 190, gy = 252, cell = 40;
  const cellOp = P(t, 0.4, 1.5);
  const hiOp = P(t, 6.2, 7.0);
  const noOrder = P(t, 12.2, 13.0);
  const cubeOp = P(t, 18.6, 19.4);
  // two neighbouring cells with clearly different initial colours
  const idxA = 6 * 12 + 5, idxB = 6 * 12 + 6;
  const ca = data.C0[idxA], cb = data.C0[idxB];
  const cys = gy + 12 * cell - (7 + 1) * cell;
  return (
    <g>
      <Label x={430} y={236} text="Initial map: C0 (random colours)" size={22} color={INK} weight={700} />
      <g opacity={cellOp}>
        <Grid12 M={data.C0} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={430} y={760} text="12 × 12 cells · row 0 at the bottom (imshow origin='lower')" size={17} color={DIM} opacity={cellOp} />
      <g opacity={hiOp}>
        <rect x={gx + 5 * cell - 3} y={cys - 3} width={2 * cell + 6} height={cell + 6} fill="none" stroke={CORAL} strokeWidth={3.2} rx={3} />
        <line x1={gx + 6 * cell + 4} y1={cys + 4} x2={790} y2={452} stroke={CORAL} strokeWidth={2} />
        <Chip x={905} y={452} text="neighbours differ" color={CORAL} opacity={hiOp} fontSize={18} />
        <text x={905} y={500} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={DIM} opacity={hiOp}>({ca[0].toFixed(2)},{ca[1].toFixed(2)},{ca[2].toFixed(2)})</text>
        <text x={905} y={522} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={DIM} opacity={hiOp}>({cb[0].toFixed(2)},{cb[1].toFixed(2)},{cb[2].toFixed(2)})</text>
      </g>
      <Label x={1350} y={236} text="Feature space: 144 prototype colours" size={22} color={INK} weight={700} opacity={P(t, 1.0, 1.8)} />
      <Cube box={{ x: 1010, y: 255, w: 680, h: 460 }} points={data.C0} pointR={5.2} pointOpacity={0.85} opacity={P(t, 1.0, 1.8)} />
      <g opacity={noOrder}>
        <Chip x={1350} y={756} text="no colour names and no target order are given" color={TEAL} opacity={noOrder} fontSize={19} />
      </g>
      <Label x={1350} y={272} text="random initial positions in the RGB cube" size={18} color={DIM} opacity={cubeOp} />
    </g>
  );
};

/* ------------------------------------------------------------ learning steps */
const Learning: SceneComp = ({ t, data }) => {
  const steps = data.steps as any[];
  const nSteps = steps.length;
  const d = 34 / nSteps;
  const si = Math.min(nSteps - 1, Math.floor(t / d));
  const tau = t - si * d;
  const step = steps[si];
  const xP = P(tau, 0.05, 0.35);
  const bmuP = P(tau, 0.35, 0.65);
  const radP = P(tau, 0.65, 0.95);
  const moveP = P(tau, 0.95, 1.85, easeInOut);
  const mb: number[][] = step.M_before;
  const ma: number[][] = step.M_after;
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP), lerp(p[2], ma[i][2], moveP)]);
  const j: number = step.j;
  const nbrs: number[] = step.neighbours;
  const x: number[] = step.x;
  const Q = 12;
  const gx = 140, gy = 246, cell = 37;
  const size = cell * Q;
  const r0 = Math.floor(j / Q), c0 = j % Q;
  const ccx = gx + (c0 + 0.5) * cell;
  const ccy = gy + size - (r0 + 0.5) * cell;
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  const phase = si < 5 ? "early steps" : si < 10 ? "middle steps" : "late steps";
  return (
    <g>
      <Label x={430} y={236} text={`Colour grid during training · ${phase}`} size={21} color={INK} weight={700} />
      <clipPath id="learnclip">
        <rect x={gx} y={gy} width={size} height={size} />
      </clipPath>
      <Grid12 M={M} x={gx} y={gy} cell={cell} highlight={bmuP > 0 ? j : null}
        highlightOpacity={bmuP} neighbors={radP > 0 ? nbrs.filter((k) => k !== j) : []} />
      {radP > 0 && step.r > 0.2 ? (
        <g clipPath="url(#learnclip)" opacity={radP}>
          <circle cx={ccx} cy={ccy} r={step.r * cell} fill="rgba(255,255,255,0.08)"
            stroke="rgba(20,23,26,0.35)" strokeWidth={5.5} strokeDasharray="9 7" />
          <circle cx={ccx} cy={ccy} r={step.r * cell} fill="none"
            stroke="#FFFFFF" strokeWidth={2.6} strokeDasharray="9 7" />
        </g>
      ) : null}
      {bmuP > 0 ? (
        <circle cx={ccx} cy={ccy} r={cell * (0.35 + 0.04 * pulse)} fill="none" stroke={CORAL} strokeWidth={3} />
      ) : null}
      <Label x={430} y={766} text={`step t = ${step.t} / ${data.total}   ·   epoch ${step.epoch} / ${data.epochs}`} size={17} color={DIM} mono />
      {/* right panel */}
      <rect x={760} y={238} width={1070} height={528} rx={16} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.1} />
      <Eq name="v_step_2" x={1295} y={258} height={68} opacity={P(t, 0.4, 1.2)} />
      {/* sample x */}
      <g opacity={xP}>
        <Label x={820} y={410} text="sampled colour x" size={20} color={INK} weight={700} anchor="start" />
        <rect x={820} y={424} width={76} height={76} rx={8} fill={rgbCss(x)} stroke={INK} strokeWidth={2} />
        <text x={915} y={452} fontFamily={MONO} fontSize={18} fill={DIM}>R = {x[0].toFixed(3)}</text>
        <text x={915} y={476} fontFamily={MONO} fontSize={18} fill={DIM}>G = {x[1].toFixed(3)}</text>
        <text x={915} y={500} fontFamily={MONO} fontSize={18} fill={DIM}>B = {x[2].toFixed(3)}</text>
      </g>
      {/* gauges */}
      <Label x={1150} y={410} text={`α(t) = ${step.eps.toFixed(3)}`} size={19} color={CORAL} anchor="start" mono />
      <rect x={1150} y={424} width={260} height={11} rx={5} fill="#E4DED1" />
      <rect x={1150} y={424} width={260 * step.eps} height={11} rx={5} fill={CORAL} />
      <Label x={1150} y={468} text={`r(t) = ${step.r.toFixed(3)}`} size={19} color={TEAL} anchor="start" mono />
      <rect x={1150} y={482} width={260} height={11} rx={5} fill="#E4DED1" />
      <rect x={1150} y={482} width={260 * Math.min(1, step.r / 6)} height={11} rx={5} fill={TEAL} />
      {/* map-space hint */}
      <Label x={1820} y={410} text={`BMU cell: ${j}`} size={19} color={CORAL} anchor="end" mono opacity={bmuP} />
      <Label x={1820} y={442} text={`inside radius: ${nbrs.length} cell(s)`} size={18} color={TEAL} anchor="end" mono opacity={radP} />
      <Label x={1820} y={478} text="updated cells flash white" size={17} color={DIM} anchor="end" opacity={radP} />
      <Label x={1295} y={640} text="cell colour = its current RGB weight vector" size={19} color={DIM} opacity={P(t, 25.2, 26.0)} />
      <Label x={1295} y={686} text="big r early: many cells change together" size={18} color={DIM} opacity={P(t, 12.6, 13.4)} />
      <Label x={1295} y={724} text="small r late: only local cells adjust" size={18} color={DIM} opacity={P(t, 18.8, 19.6)} />
    </g>
  );
};

/* ------------------------------------------------------------ evolution */
const Evolution: SceneComp = ({ t, data }) => {
  const p = clamp01((t - 0.6) / 33.4);
  const snap = snapAt(data.snapshots, p);
  const gx = 200, gy = 240, cell = 42;
  const size = cell * 12;
  return (
    <g>
      <Label x={464} y={236} text="Training evolution: every frame is an actual snapshot" size={21} color={INK} weight={700} />
      <Grid12 M={snap.M} x={gx} y={gy} cell={cell} />
      <Label x={464} y={772} text={`step t = ${snap.t} / ${data.total}   ·   epoch ${snap.epoch} / ${data.epochs}`} size={18} color={DIM} mono />
      {/* right side */}
      <rect x={790} y={238} width={1040} height={520} rx={16} fill={PANEL} fillOpacity={0.55} stroke={INK} strokeOpacity={0.1} />
      <Label x={1310} y={300} text="progress through training" size={22} color={INK} weight={700} />
      <rect x={900} y={332} width={820} height={16} rx={8} fill="#E4DED1" />
      <rect x={900} y={332} width={820 * p} height={16} rx={8} fill={CORAL} />
      {[0, 10, 20, 30].map((ep) => (
        <text key={ep} x={900 + 820 * (ep / 30)} y={378} textAnchor="middle" fontFamily={MONO} fontSize={16} fill={DIM}>
          ep {ep}
        </text>
      ))}
      <Label x={900} y={450} text={`epoch ${snap.epoch} / ${data.epochs}`} size={26} color={INK} weight={700} anchor="start" mono />
      <Label x={900} y={505} text={`α(t) = ${snap.eps.toFixed(2)}`} size={21} color={CORAL} anchor="start" mono />
      <rect x={900} y={520} width={760} height={12} rx={6} fill="#E4DED1" />
      <rect x={900} y={520} width={760 * snap.eps} height={12} rx={6} fill={CORAL} />
      <Label x={900} y={570} text={`r(t) = ${snap.r.toFixed(2)} cells`} size={21} color={TEAL} anchor="start" mono />
      <rect x={900} y={585} width={760} height={12} rx={6} fill="#E4DED1" />
      <rect x={900} y={585} width={760 * Math.min(1, snap.r / 6)} height={12} rx={6} fill={TEAL} />
      <Label x={1310} y={650} text="similar RGB colours become neighbours on the grid" size={21} color={DIM} opacity={P(t, 6.4, 7.2)} />
      <Label x={1310} y={694} text="the ordering comes from RGB distances + neighbourhood updates" size={19} color={DIM} opacity={P(t, 12.8, 13.6)} />
      <Label x={1310} y={738} text="no target arrangement was given to the algorithm" size={19} color= {TEAL} opacity={P(t, 26.0, 26.8)} />
    </g>
  );
};

/* ------------------------------------------------------------ final + validation */
const Final: SceneComp = ({ t, data }) => {
  const gx = 110, gy = 262, cell = 38;
  const samples: any[] = data.sample_cells;
  const tableIn = P(t, 6.4, 7.2);
  const cmpIn = P(t, 19.2, 20.0);
  const note3d = P(t, 25.8, 26.6);
  const nextOp = P(t, 33.6, 34.4);
  return (
    <g>
      <Label x={338} y={240} text="Final map = actual Python output C" size={21} color={INK} weight={700} />
      <g opacity={P(t, 0.3, 1.2)}>
        <Grid12 M={data.final} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={338} y={748} text="C.reshape(12, 12, 3) · nearest-neighbour display" size={17} color={DIM} mono />
      <Label x={338} y={776} text="each square shows the exact RGB vector stored in C" size={18} color={TEAL} />
      {/* numeric table */}
      <g opacity={tableIn}>
        <rect x={620} y={240} width={540} height={340} rx={14} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <text x={646} y={278} fontFamily={SANS} fontSize={20} fontWeight={700} fill={INK}>RGB values read from the Python run</text>
        {samples.map((s, i) => {
          const rowOp = P(t, 13.0 + i * 0.35, 13.6 + i * 0.35);
          const y = 306 + i * 52;
          return (
            <g key={i} opacity={rowOp}>
              <rect x={646} y={y} width={36} height={36} rx={4} fill={rgbCss(s.rgb)} stroke={INK} strokeWidth={1.6} />
              <text x={696} y={y + 24} fontFamily={MONO} fontSize={17} fill={INK}>cell {s.cell[0]},{s.cell[1]}</text>
              <text x={834} y={y + 24} fontFamily={MONO} fontSize={15} fill={DIM}>i={s.index}</text>
              <text x={918} y={y + 24} fontFamily={MONO} fontSize={16} fill={TEAL}>
                ({s.rgb[0].toFixed(2)}, {s.rgb[1].toFixed(2)}, {s.rgb[2].toFixed(2)})
              </text>
            </g>
          );
        })}
        <text x={646} y={568} fontFamily={SANS} fontSize={15} fill={DIM}>values rounded to 2 decimals for display only</text>
      </g>
      {/* before / after */}
      <g opacity={cmpIn}>
        <Label x={1440} y={268} text="initial → final (same code, same colours)" size={20} color={INK} weight={700} />
        <Grid12 M={data.C0} x={1220} y={300} cell={15} />
        <Grid12 M={data.final} x={1510} y={300} cell={15} />
        <Label x={1310} y={500} text="initial C0" size={18} color={DIM} />
        <Label x={1600} y={500} text="final C" size={18} color={CORAL} weight={700} />
        <line x1={1424} y1={390} x2={1492} y2={390} stroke={CORAL} strokeWidth={3} />
        <polygon points="1492,382 1508,390 1492,398" fill={CORAL} />
        <Label x={1550} y={552} text="similar colours now sit in neighbouring cells" size={19} color={TEAL} opacity={P(t, 19.6, 20.4)} />
      </g>
      <g opacity={note3d}>
        <rect x={1220} y={582} width={620} height={118} rx={12} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.12} />
        <Label x={1530} y={616} text="2-D map over 3-D RGB space:" size={19} color={INK} weight={700} />
        <Label x={1530} y={648} text="it cannot preserve every distance in the RGB cube exactly" size={18} color={DIM} />
        <Label x={1530} y={676} text="the grid organizes colours; it is not a metric copy of the cube" size={16} color={DIM} />
      </g>
      <g opacity={nextOp}>
        <rect x={640} y={708} width={780} height={54} rx={14} fill={INK} fillOpacity={0.92} />
        <text x={1030} y={743} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={PANEL}>
          04 · Understanding the Python implementation
        </text>
      </g>
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, data: Data, initial: Initial, learning: Learning, evolution: Evolution, final: Final,
};
