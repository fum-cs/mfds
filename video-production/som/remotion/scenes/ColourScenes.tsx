import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, Eq, Chip, Label, rgbCss, snapAt, Grid12, CodeView,
} from "../lib";
import { Gauge } from "../widgets";
import { SceneComp } from "../VideoFrame";

/* RGB cube projection */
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
}> = ({ box, points = [], pointR = 4, pointOpacity = 0.9, opacity = 1, n, axes = true }) => (
  <g opacity={opacity}>
    {CUBE_EDGES.map(([a, b], k) => {
      const p = cubeProj(a[0], a[1], a[2], box);
      const q = cubeProj(b[0], b[1], b[2], box);
      return <line key={k} x1={p.x} y1={p.y} x2={q.x} y2={q.y} stroke={INK} strokeOpacity={0.28} strokeWidth={1.8} />;
    })}
    {axes ? (
      <g fontFamily={SANS} fontSize={23} fontWeight={700}>
        <text x={cubeProj(1, 0, 0, box).x + 16} y={cubeProj(1, 0, 0, box).y + 18} fill={CORAL}>R</text>
        <text x={cubeProj(0, 1, 0, box).x - 26} y={cubeProj(0, 1, 0, box).y + 18} fill={TEAL}>G</text>
        <text x={cubeProj(0, 0, 1, box).x - 24} y={cubeProj(0, 0, 1, box).y - 6} fill={BLUE}>B</text>
      </g>
    ) : null}
    {points.slice(0, n ?? points.length).map((p, i) => {
      const q = cubeProj(p[0], p[1], p[2], box);
      return <circle key={i} cx={q.x} cy={q.y} r={pointR} fill={rgbCss(p)} opacity={pointOpacity} stroke="#00000022" strokeWidth={0.6} />;
    })}
  </g>
);

const Title: SceneComp = ({ t, data }) => {
  const cell = 24;
  const gx = 960 - (12 * cell) / 2, gy = 440;
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={60} fontWeight={700} fill={INK}>
        Colour Organization with a Two-Dimensional SOM
      </text>
      <text x={960} y={350} textAnchor="middle" fontFamily={SANS} fontSize={27} fill={TEAL}>
        A 12×12 map of 144 RGB prototypes over 500 random RGB samples
      </text>
      <g opacity={P(t, 0.4, 1.4)}>
        <Grid12 M={data.final} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={960} y={852} text="the ordering of colours is learned, not prescribed" size={24} color={DIM} opacity={P(t, 1.4, 2.4)} />
    </g>
  );
};

/* rgb data */
const Rgb: SceneComp = ({ t, data }) => {
  const box: Box3 = { x: 130, y: 260, w: 720, h: 530 };
  const nPts = Math.ceil(500 * P(t, 0.4, 3.4));
  return (
    <g>
      <Label x={490} y={238} text="Feature space: 500 RGB samples in a 3-D cube" size={25} color={INK} weight={700} />
      <Cube box={box} points={data.colours} n={nPts} pointR={5} pointOpacity={0.82} opacity={P(t, 0.2, 0.9)} />
      <Label x={490} y={842} text="each dot = one RGB colour (R, G, B) with values in [0, 1]" size={22} color={DIM} opacity={P(t, 1.0, 2.0)} />
      <g opacity={P(t, 0.4, 1.2)}>
        <rect x={930} y={240} width={920} height={560} rx={16} fill={PANEL} fillOpacity={0.6} stroke={INK} strokeOpacity={0.1} />
      </g>
      <Eq name="rgb" x={1390} y={272} height={52} opacity={P(t, 1.0, 1.8)} />
      <Label x={1390} y={386} text="500 random RGB samples: colour = point in 3-D feature space" size={23} color={DIM} opacity={P(t, 0.6, 1.4)} />
      <Label x={1390} y={442} text="map: 12 × 12 grid = 144 neurons in a 2-D map space" size={23} color={INK} weight={700} opacity={P(t, 12.6, 13.4)} />
      <Label x={1390} y={494} text="each neuron has its own RGB weight vector m_i ∈ [0,1]³" size={23} color={TEAL} opacity={P(t, 16.0, 17.0)} />
      <g opacity={P(t, 16.0, 17.0)}>
        <Grid12 M={data.C0} x={1262} y={540} cell={18} />
        <Label x={1390} y={806} text="initial 12×12 grid of random prototype colours C0" size={21} color={DIM} />
      </g>
    </g>
  );
};

const Initial: SceneComp = ({ t, data }) => {
  const gx = 160, gy = 250, cell = 44;
  const idxA = 6 * 12 + 5, idxB = 6 * 12 + 6;
  const ca = data.C0[idxA], cb = data.C0[idxB];
  const cys = gy + 12 * cell - (7 + 1) * cell;
  return (
    <g>
      <Label x={420} y={238} text="Initial map: C0 (random colours)" size={25} color={INK} weight={700} />
      <g opacity={P(t, 0.3, 1.3)}>
        <Grid12 M={data.C0} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={420} y={826} text="12 × 12 cells · row 0 at the bottom (origin='lower')" size={21} color={DIM} />
      <g opacity={P(t, 6.2, 7.0)}>
        <rect x={gx + 5 * cell - 4} y={cys - 4} width={2 * cell + 8} height={cell + 8} fill="none" stroke={CORAL} strokeWidth={3.6} rx={3} />
        <Chip x={880} y={360} text="neighbours differ" color={CORAL} fontSize={22} />
        <text x={880} y={406} textAnchor="middle" fontFamily={MONO} fontSize={17} fill={DIM}>({ca[0].toFixed(2)},{ca[1].toFixed(2)},{ca[2].toFixed(2)})</text>
        <text x={880} y={436} textAnchor="middle" fontFamily={MONO} fontSize={17} fill={DIM}>({cb[0].toFixed(2)},{cb[1].toFixed(2)},{cb[2].toFixed(2)})</text>
      </g>
      <Label x={1370} y={238} text="Feature space: 144 prototype colours" size={25} color={INK} weight={700} opacity={P(t, 1.0, 1.8)} />
      <Cube box={{ x: 1020, y: 260, w: 700, h: 470 }} points={data.C0} pointR={5.5} pointOpacity={0.85} opacity={P(t, 1.0, 1.8)} />
      <Chip x={1370} y={812} text="no colour names and no target order are given" color={TEAL} opacity={P(t, 13.0, 14.0)} fontSize={22} />
    </g>
  );
};

/* learning */
const Learning: SceneComp = ({ t, data }) => {
  const steps = data.steps as any[];
  const nSteps = steps.length;
  const d = 30 / nSteps;
  const si = Math.min(nSteps - 1, Math.floor(t / d));
  const tau = t - si * d;
  const step = steps[si];
  const xP = P(tau, 0.05, 0.35), bmuP = P(tau, 0.35, 0.65), radP = P(tau, 0.65, 0.95), moveP = P(tau, 0.95, 1.85, easeInOut);
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP), lerp(p[2], ma[i][2], moveP)]);
  const j: number = step.j, nbrs: number[] = step.neighbours, x: number[] = step.x, Q = 12;
  const gx = 120, gy = 250, cell = 40, size = cell * Q;
  const r0 = Math.floor(j / Q), c0 = j % Q;
  const ccx = gx + (c0 + 0.5) * cell, ccy = gy + size - (r0 + 0.5) * cell;
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  const phase = si < 5 ? "early steps" : si < 10 ? "middle steps" : "late steps";
  return (
    <g>
      <Label x={400} y={238} text={`Colour grid during training · ${phase}`} size={24} color={INK} weight={700} />
      <clipPath id="learnclip"><rect x={gx} y={gy} width={size} height={size} /></clipPath>
      <Grid12 M={M} x={gx} y={gy} cell={cell} highlight={bmuP > 0 ? j : null}
        highlightOpacity={bmuP} neighbors={radP > 0 ? nbrs.filter((k) => k !== j) : []} />
      {radP > 0 && step.r > 0.2 ? (
        <g clipPath="url(#learnclip)" opacity={radP}>
          <circle cx={ccx} cy={ccy} r={step.r * cell} fill="rgba(255,255,255,0.08)" stroke="rgba(20,23,26,0.35)" strokeWidth={5.5} strokeDasharray="9 7" />
          <circle cx={ccx} cy={ccy} r={step.r * cell} fill="none" stroke="#FFFFFF" strokeWidth={2.6} strokeDasharray="9 7" />
        </g>
      ) : null}
      {bmuP > 0 ? <circle cx={ccx} cy={ccy} r={cell * (0.35 + 0.04 * pulse)} fill="none" stroke={CORAL} strokeWidth={3} /> : null}
      <Label x={400} y={812} text={`step t = ${step.t} / ${data.total}   ·   epoch ${step.epoch} / ${data.epochs}`} size={21} color={DIM} mono />
      <rect x={720} y={240} width={1130} height={555} rx={16} fill={PANEL} fillOpacity={0.6} stroke={INK} strokeOpacity={0.1} />
      <Eq name="hard_update" x={1285} y={260} height={100} opacity={P(t, 0.4, 1.2)} />
      <g opacity={xP}>
        <Label x={780} y={436} text="sampled colour x" size={23} color={INK} weight={700} anchor="start" />
        <rect x={780} y={452} width={86} height={86} rx={8} fill={rgbCss(x)} stroke={INK} strokeWidth={2.2} />
        <text x={888} y={480} fontFamily={MONO} fontSize={21} fill={DIM}>R = {x[0].toFixed(3)}</text>
        <text x={888} y={510} fontFamily={MONO} fontSize={21} fill={DIM}>G = {x[1].toFixed(3)}</text>
        <text x={888} y={540} fontFamily={MONO} fontSize={21} fill={DIM}>B = {x[2].toFixed(3)}</text>
      </g>
      <g opacity={P(t, 0.6, 1.4)}>
        <Gauge x={1120} y={440} w={420} label="ε(t)" value={step.eps.toFixed(3)} frac={step.eps} color={CORAL} />
        <Gauge x={1120} y={530} w={420} label="r(t)" value={`${step.r.toFixed(3)} cells`} frac={step.r / 6} color={TEAL} />
        <Label x={1665} y={444} text={`BMU cell: ${j}`} size={22} color={CORAL} mono anchor="end" opacity={bmuP} />
        <Label x={1665} y={484} text={`inside radius: ${nbrs.length} cells`} size={21} color={TEAL} mono anchor="end" opacity={radP} />
      </g>
      <Label x={1285} y={650} text="cell colour = its current RGB weight vector" size={23} color={DIM} opacity={P(t, 22.0, 23.0)} />
      <Label x={1285} y={700} text="big r early: many cells change together" size={22} color={DIM} opacity={P(t, 8.0, 9.0)} />
      <Label x={1285} y={744} text="small r late: only local cells adjust" size={22} color={DIM} opacity={P(t, 16.0, 17.0)} />
      <Label x={1285} y={790} text="actual steps from the seed-0 colour run" size={21} color= {TEAL} opacity={P(t, 2.0, 3.0)} />
    </g>
  );
};

/* evolution */
const Evolution: SceneComp = ({ t, data }) => {
  const p = clamp01((t - 0.6) / 32.4);
  const snap = snapAt(data.snapshots, p);
  const gx = 160, gy = 250, cell = 44;
  return (
    <g>
      <Label x={424} y={238} text="Training evolution: every frame is an actual snapshot" size={24} color={INK} weight={700} />
      <Grid12 M={snap.M} x={gx} y={gy} cell={cell} />
      <Label x={424} y={826} text={`step t = ${snap.t} / ${data.total}   ·   epoch ${snap.epoch} / ${data.epochs}`} size={21} color={DIM} mono />
      <rect x={780} y={240} width={1080} height={560} rx={16} fill={PANEL} fillOpacity={0.6} stroke={INK} strokeOpacity={0.1} />
      <Label x={1320} y={296} text="progress through training" size={25} color={INK} weight={700} />
      <rect x={880} y={326} width={880} height={18} rx={9} fill="#E4DED1" />
      <rect x={880} y={326} width={880 * p} height={18} rx={9} fill={CORAL} />
      {[0, 10, 20, 30].map((ep) => (
        <text key={ep} x={880 + 880 * (ep / 30)} y={378} textAnchor="middle" fontFamily={MONO} fontSize={19} fill={DIM}>ep {ep}</text>
      ))}
      <Label x={880} y={468} text={`epoch ${snap.epoch} / ${data.epochs}`} size={30} color={INK} weight={700} anchor="start" mono />
      <Gauge x={880} y={520} w={760} label="ε(t)" value={snap.eps.toFixed(2)} frac={snap.eps} color={CORAL} />
      <Gauge x={880} y={620} w={760} label="r(t)" value={`${snap.r.toFixed(2)} cells`} frac={snap.r / 6} color={TEAL} />
      <Label x={1320} y={710} text="similar RGB colours become neighbours on the grid" size={23} color={DIM} opacity={P(t, 6.0, 7.0)} />
      <Label x={1320} y={754} text="no target arrangement was given to the algorithm" size={23} color= {TEAL} weight={700} opacity={P(t, 22.0, 23.0)} />
    </g>
  );
};

/* final map + validation */
const Final: SceneComp = ({ t, data }) => {
  const gx = 100, gy = 250, cell = 40;
  const samples: any[] = data.sample_cells;
  const tableIn = P(t, 5.0, 6.0), cmpIn = P(t, 16.0, 17.0), note3d = P(t, 22.0, 23.0);
  return (
    <g>
      <Label x={340} y={238} text="Final map = actual Python output C" size={24} color={INK} weight={700} />
      <g opacity={P(t, 0.3, 1.2)}>
        <Grid12 M={data.final} x={gx} y={gy} cell={cell} />
      </g>
      <Label x={340} y={790} text="C.reshape(12, 12, 3) · nearest-neighbour display" size={20} color={DIM} mono />
      <Label x={340} y={830} text="each square shows the exact RGB vector stored in C" size={21} color= {TEAL} />
      <g opacity={tableIn}>
        <rect x={640} y={240} width={540} height={360} rx={14} fill={PANEL} fillOpacity={0.75} stroke={INK} strokeOpacity={0.12} />
        <text x={666} y={280} fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>RGB values read from the Python run</text>
        {samples.map((s, i) => {
          const rowOp = P(t, 7.0 + i * 0.35, 7.6 + i * 0.35);
          const y = 306 + i * 54;
          return (
            <g key={i} opacity={rowOp}>
              <rect x={666} y={y} width={38} height={38} rx={4} fill={rgbCss(s.rgb)} stroke={INK} strokeWidth={1.8} />
              <text x={718} y={y + 26} fontFamily={MONO} fontSize={19} fill={INK}>cell {s.cell[0]},{s.cell[1]}</text>
              <text x={858} y={y + 26} fontFamily={MONO} fontSize={18} fill={DIM}>i={s.index}</text>
              <text x={938} y={y + 26} fontFamily={MONO} fontSize={18} fill={TEAL}>
                ({s.rgb[0].toFixed(2)}, {s.rgb[1].toFixed(2)}, {s.rgb[2].toFixed(2)})
              </text>
            </g>
          );
        })}
        <text x={666} y={584} fontFamily={SANS} fontSize={17} fill={DIM}>values rounded to 2 decimals for display only</text>
      </g>
      <g opacity={cmpIn}>
        <Label x={1460} y={268} text="initial → final" size={23} color={INK} weight={700} />
        <Grid12 M={data.C0} x={1230} y={310} cell={16} />
        <Grid12 M={data.final} x={1530} y={310} cell={16} />
        <Label x={1326} y={526} text="initial C0" size={20} color={DIM} />
        <Label x={1626} y={526} text="final C" size={20} color={CORAL} weight={700} />
        <Label x={1460} y={578} text="similar colours now sit in neighbouring cells" size={21} color= {TEAL} />
      </g>
      <g opacity={note3d}>
        <rect x={1230} y={610} width={660} height={140} rx={12} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <Label x={1560} y={650} text="2-D map over 3-D RGB space:" size={22} color={INK} weight={700} />
        <Label x={1560} y={690} text="it cannot preserve every distance in the RGB cube exactly" size={20} color={DIM} />
        <Label x={1560} y={726} text="the grid organizes colours; it is not a metric copy" size={20} color= {TEAL} />
      </g>
    </g>
  );
};

/* concise python walkthrough */
const Python: SceneComp = ({ t, data }) => {
  const lines = [
    { text: "Q = 12" },
    { text: "node_c = np.array([[i, j] for i in range(Q) for j in range(Q)], float)" },
    { text: "rng = np.random.default_rng(4)" },
    { text: "colours = rng.uniform(0.0, 1.0, size=(500, 3))" },
    { text: "C0 = rng.uniform(0.0, 1.0, size=(Q * Q, 3))" },
    { text: "C = som(colours, C0, epochs=30, R0=6.0, node=node_c)" },
    { text: "ax.imshow(C.reshape(Q, Q, 3), interpolation=\"nearest\")" },
  ];
  const active: number[] = [];
  if (t < 6) active.push(0);
  else if (t < 12) active.push(2, 3, 4);
  else if (t < 18) active.push(5);
  else if (t < 24) active.push(6);
  else if (t < 29) active.push(6);
  else active.push(5, 6);
  return (
    <g>
      <CodeView x={40} y={220} w={1150} lines={lines} active={active} fontSize={21} lineHeight={46} title="COLOUR EXAMPLE — SAME som() FUNCTION" />
      <g opacity={P(t, 0.4, 1.2)}>
        <rect x={1220} y={240} width={620} height={560} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.12} />
        <Label x={1530} y={284} text="144 RGB weight vectors → 12 × 12 map" size={22} color={INK} weight={700} />
      </g>
      <g opacity={P(t, 6.0, 7.0)}>
        <Eq name="code_reshape" x={1530} y={330} height={48} anchor="middle" />
      </g>
      <g opacity={P(t, 12.0, 13.0)}>
        <Label x={1315} y={408} text="random C0" size={20} color={DIM} />
        <Label x={1640} y={408} text="trained C" size={20} color={CORAL} weight={700} />
        <Grid12 M={data.C0} x={1245} y={424} cell={13} />
      </g>
      <g opacity={P(t, 16.0, 17.0)}>
        <Grid12 M={data.final} x={1484} y={424} cell={26} />
        <Label x={1530} y={782} text="C.reshape(12, 12, 3) — exact RGB values" size={21} color={INK} />
      </g>
      <Label x={960} y={852} text="shape 144 × 3  →  12 × 12 × 3 · nearest keeps each cell's exact colour" size={23} color= {TEAL} opacity={P(t, 20.0, 21.0)} />
    </g>
  );
};

/* wrap */
const Wrap: SceneComp = ({ t }) => (
  <g>
    <rect x={180} y={250} width={1560} height={500} rx={20} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
    <Label x={960} y={330} text="Summary" size={42} color={INK} weight={700} />
    {[
      "2-D grid of 144 prototypes · 3-D RGB feature space",
      "hard-radius online updates with decaying ε and r",
      "similar colours become neighbours without a prescribed order",
      "a 2-D map cannot preserve all distances of the 3-D cube",
    ].map((line, i) => (
      <g key={i} opacity={P(t, 0.6 + i * 2.2, 1.4 + i * 2.2)}>
        <circle cx={280} cy={420 + i * 78} r={7} fill={CORAL} />
        <text x={320} y={430 + i * 78} fontFamily={SANS} fontSize={28} fill={INK}>{line}</text>
      </g>
    ))}
  </g>
);

export const SCENES: Record<string, SceneComp> = {
  title: Title, rgb: Rgb, initial: Initial, learning: Learning, evolution: Evolution,
  final: Final, python: Python, wrap: Wrap,
};
