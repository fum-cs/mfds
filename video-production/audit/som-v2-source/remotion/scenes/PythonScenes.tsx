import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, snapAt, Grid12, rgbCss,
} from "../lib";
import { SceneComp } from "../VideoFrame";
import colorData from "../data/color.json";

const DOM = { xmin: -1.25, xmax: 1.25, ymin: -0.78, ymax: 1.20 };
const lin = (x: number) => x;

const VCloud: React.FC<{ plot: any; X: number[][] }> = ({ plot, X }) => (
  <g>
    {X.map((pt, i) => (
      <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.5} fill={TEAL} opacity={0.35} />
    ))}
  </g>
);

const ChainLine: React.FC<{
  plot: any; M: number[][]; r?: number; ring?: number | null; selected?: number[];
  ringColor?: string; selectedColor?: string; pulse?: number; colorAt?: (i: number) => string;
}> = ({ plot, M, r = 6.5, ring = null, selected = [], ringColor = CORAL, selectedColor = "#7FA9B0", pulse = 0, colorAt }) => (
  <g>
    {M.map((p, i) => i < M.length - 1 ? (
      <line key={i} x1={plot.X(p[0])} y1={plot.Y(p[1])} x2={plot.X(M[i + 1][0])} y2={plot.Y(M[i + 1][1])}
        stroke="#8C3B26" strokeWidth={2.2} opacity={0.75} />
    ) : null)}
    {M.map((p, i) => {
      const isR = ring === i;
      const isS = selected.includes(i);
      return (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])}
          r={isR ? r + 2 + pulse : isS ? r + 1 : r}
          fill={isR ? ringColor : isS ? selectedColor : colorAt ? colorAt(i) : chainColor(i, M.length)}
          stroke={INK} strokeWidth={1.3} />
      );
    })}
  </g>
);

/* ------------------------------------------------------------ title */
const Title: SceneComp = ({ t }) => {
  const lines = [
    "def som(X, M, epochs=40, R0=2.0, seed=0, node=None, snapshots=None):",
    "    ...",
    "    j = int(np.argmin(((M - x) ** 2).sum(axis=1)))",
    "    neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2",
    "    M[neighbours] += eps * (x - M[neighbours])",
    "    return M",
  ];
  const active = Math.floor(clamp01(t / 6.4) * 6);
  return (
    <g>
      <text x={960} y={288} textAnchor="middle" fontFamily={SANS} fontSize={62} fontWeight={700} fill={INK}>
        Understanding the Python Implementation
      </text>
      <text x={960} y={344} textAnchor="middle" fontFamily={SANS} fontSize={26} fill={TEAL}>
        Connecting the SOM equations to the course code
      </text>
      <g opacity={P(t, 0.3, 1.1)}>
        <rect x={380} y={410} width={1160} height={300} rx={16} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
        {lines.map((ln, i) => (
          <g key={i}>
            {active === i ? (
              <rect x={400} y={432 + i * 42} width={1120} height={36} rx={6} fill={CORAL} fillOpacity={0.12} />
            ) : null}
            <text x={416} y={458 + i * 42} fontFamily={MONO} fontSize={21} fill={active === i ? INK : DIM}
              xmlSpace="preserve">{ln}</text>
          </g>
        ))}
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ setup */
const Setup: SceneComp = ({ t, data }) => {
  const lines = [
    { text: "rng = np.random.default_rng(2)" },
    { text: "u = rng.uniform(0.0, 1.0, 150)" },
    { text: "side = rng.integers(0, 2, 150) * 2 - 1" },
    { text: "Xv = np.c_[side * u, u] + rng.normal(0.0, 0.06, (150, 2))" },
    { text: "n_nodes = 20" },
    { text: "node_v = np.c_[np.arange(n_nodes), np.zeros(n_nodes)]" },
    { text: "M0_v = np.c_[np.full(n_nodes, 0.55), np.linspace(-0.6, 0.6, n_nodes)]" },
  ];
  const active: number[] = [];
  if (t >= 0.4 && t < 6.6) active.push(0, 1, 2, 3);
  else if (t >= 6.8 && t < 13.2) active.push(4, 5);
  else if (t >= 13.2 && t < 19.4) active.push(6);
  else if (t >= 19.4) active.push(5, 6);
  const mapOp = P(t, 6.8, 7.6);
  const featOp = P(t, 13.2, 14.0);
  const n = 20;
  const mx0 = 1060, mx1 = 1800, my = 330;
  const mx = (i: number) => mx0 + (i / (n - 1)) * (mx1 - mx0);
  const plot = makePlot({ x: 960, y: 452, w: 900, h: 312 }, DOM);
  return (
    <g>
      <rect x={50} y={235} width={920} height={345} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={72} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>V-SHAPED DATA AND 1-D MAP</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const isAny = active.length > 0;
        const y = 292 + i * 40;
        return (
          <g key={i}>
            {isA ? <rect x={62} y={y - 26} width={896} height={36} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={62} y={y - 26} width={5} height={36} rx={2} fill={CORAL} /> : null}
            <text x={78} y={y} fontFamily={MONO} fontSize={18} fill={INK} opacity={isAny && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      <g opacity={P(t, 7.2, 8.0)}>
        <Chip x={320} y={650} text="node_v: fixed map coordinates" color={TEAL} opacity={P(t, 7.2, 8.0) * (t >= 19.4 ? 1 : 0.95)} fontSize={19} />
        <Label x={320} y={704} text="20 nodes on a 1-D chain: neighbours are k−1 and k+1" size={18} color={DIM} opacity={P(t, 8.0, 8.8)} />
        <Chip x={320} y={748} text="M0_v: weight vectors in feature space" color={CORAL} opacity={P(t, 13.6, 14.4)} fontSize={19} />
      </g>
      {/* map chain */}
      <Label x={1430} y={246} text="Map space: node_v (row, column)" size={20} color={INK} weight={700} opacity={mapOp} />
      <g opacity={mapOp}>
        {Array.from({ length: n - 1 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
        ))}
        {Array.from({ length: n }).map((_, i) => (
          <circle key={i} cx={mx(i)} cy={my} r={8} fill={chainColor(i, n)} stroke={INK} strokeWidth={1.2} />
        ))}
        <Label x={mx(0)} y={my + 26} text="0" size={15} color={DIM} anchor="start" mono />
        <Label x={mx(n - 1)} y={my + 26} text="19" size={15} color={DIM} anchor="end" mono />
      </g>
      {/* feature space */}
      <Label x={1410} y={434} text="Feature space: Xv (data) and M0_v (initial chain)" size={20} color={INK} weight={700} opacity={featOp} />
      <g opacity={featOp}>
        <PlotPanel plot={plot} labels={false} />
        <VCloud plot={plot} X={data.X} />
        <ChainLine plot={plot} M={data.M0} r={5.5} />
        <Label x={plot.X(0.63)} y={plot.Y(0.05)} text="M0_v" size={18} color={CORAL} weight={700} anchor="start" opacity={P(t, 16.0, 16.8)} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ loops */
const Loops: SceneComp = ({ t }) => {
  const lines = [
    { text: "def som(X, M, epochs=40, R0=2.0, seed=0, node=None, snapshots=None):" },
    { text: "    rng = np.random.default_rng(seed)" },
    { text: "    M = M.copy()" },
    { text: "    total = epochs * len(X)" },
    { text: "    t = 0" },
    { text: "    for epoch in range(epochs):" },
    { text: "        for _ in range(len(X)):" },
    { text: "            ...  # one online update" },
  ];
  const active: number[] = [];
  if (t < 7.0) active.push(0);
  else if (t < 12.4) active.push(2);
  else if (t < 18.4) active.push(3);
  else active.push(5, 6);
  const copyOp = P(t, 7.0, 7.8);
  const totalOp = P(t, 12.6, 13.4);
  const loopOp = P(t, 18.6, 19.4);
  const p = clamp01((t - 19.4) / 6.0);
  const epoch = Math.min(39, Math.floor(p * 40));
  const sample = Math.min(149, Math.floor((p * 40 % 1) * 150));
  return (
    <g>
      <rect x={40} y={235} width={980} height={430} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={62} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>THE som() FUNCTION</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const isAny = active.length > 0;
        const y = 296 + i * 42;
        return (
          <g key={i}>
            {isA ? <rect x={52} y={y - 27} width={956} height={37} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={52} y={y - 27} width={5} height={37} rx={2} fill={CORAL} /> : null}
            <text x={68} y={y} fontFamily={MONO} fontSize={18.5} fill={INK} opacity={isAny && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      <Label x={530} y={706} text="X: 150×2 data · M: 20×2 weights · node: 20×2 map coordinates" size={18} color={DIM} opacity={P(t, 0.8, 1.6)} />
      <Label x={530} y={742} text="defaults from the course: epochs=40, R0=2.0, seed=0" size={18} color={DIM} opacity={P(t, 1.2, 2.0)} />
      {/* right: copy diagram */}
      <g opacity={copyOp}>
        <rect x={1080} y={255} width={740} height={130} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.12} />
        <Label x={1450} y={292} text="M = M.copy(): work on a copy" size={21} color={INK} weight={700} />
        <rect x={1110} y={312} width={220} height={46} rx={8} fill="#E4DED1" stroke={INK} strokeOpacity={0.3} />
        <text x={1220} y={342} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={DIM}>M (input) unchanged</text>
        <line x1={1340} y1={335} x2={1410} y2={335} stroke={CORAL} strokeWidth={2.6} />
        <polygon points="1410,327 1426,335 1410,343" fill={CORAL} />
        <rect x={1440} y={312} width={340} height={46} rx={8} fill={CORAL} fillOpacity={0.14} stroke={CORAL} strokeOpacity={0.4} />
        <text x={1610} y={342} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={CORAL}>M (copy) is updated</text>
      </g>
      {/* total */}
      <g opacity={totalOp}>
        <rect x={1080} y={408} width={740} height={92} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.12} />
        <text x={1450} y={466} textAnchor="middle" fontFamily={MONO} fontSize={24} fill={INK}>
          total = 40 × 150 = 6000 updates
        </text>
      </g>
      {/* nested loops */}
      <g opacity={loopOp}>
        <rect x={1080} y={524} width={740} height={170} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.12} />
        <rect x={1110} y={548} width={680} height={54} rx={10} fill={CORAL} fillOpacity={0.10} stroke={CORAL} strokeOpacity={0.45} />
        <text x={1130} y={582} fontFamily={MONO} fontSize={18} fill={INK}>outer loop: epoch = {String(epoch).padStart(2, "0")} / 39</text>
        <rect x={1150} y={618} width={640} height={52} rx={10} fill={TEAL} fillOpacity={0.10} stroke={TEAL} strokeOpacity={0.45} />
        <text x={1170} y={650} fontFamily={MONO} fontSize={18} fill={INK}>inner loop: sample = {String(sample).padStart(3, "0")} / 149</text>
        <Label x={1450} y={738} text="one inner iteration = one online SOM update" size={18} color={DIM} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ BMU */
const Bmu: SceneComp = ({ t, data }) => {
  const step = data.steps[8]; // t = 2995
  const lines = [
    { text: "x = X[rng.integers(len(X))]" },
    { text: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
  ];
  const active = t < 19.4 ? [0] : [1];
  const plot = makePlot({ x: 1000, y: 245, w: 510, h: 355 }, DOM);
  const x: number[] = step.x;
  const j: number = step.j;
  const M: number[][] = step.M_before;
  const dists = M.map((p) => (p[0] - x[0]) ** 2 + (p[1] - x[1]) ** 2);
  const maxD = Math.max(...dists);
  const xP = P(t, 0.5, 1.3);
  const linesP = P(t, 6.2, 7.2);
  const barsP = P(t, 12.6, 13.6);
  const winnerP = P(t, 19.6, 20.5);
  const eqP = P(t, 26.2, 27.0);
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  return (
    <g>
      <rect x={50} y={235} width={930} height={165} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={72} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>INSIDE THE LOOP: SAMPLE AND WINNER</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const y = 304 + i * 52;
        return (
          <g key={i}>
            {isA ? <rect x={62} y={y - 32} width={906} height={46} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={62} y={y - 32} width={5} height={46} rx={2} fill={CORAL} /> : null}
            <text x={78} y={y} fontFamily={MONO} fontSize={21} fill={INK} opacity={active.length && !isA ? 0.55 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      {/* trace */}
      <rect x={50} y={420} width={930} height={345} rx={14} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
      <text x={78} y={462} fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>What each line does on this step</text>
      <g opacity={xP}>
        <circle cx={84} cy={508} r={7} fill={BLUE} />
        <text x={102} y={514} fontFamily={MONO} fontSize={18} fill={INK}>x = ({x[0].toFixed(2)}, {x[1].toFixed(2)})</text>
        <text x={500} y={514} fontFamily={SANS} fontSize={18} fill={DIM}>one random sample from Xv</text>
      </g>
      <g opacity={linesP}>
        <circle cx={84} cy={560} r={7} fill={TEAL} />
        <text x={102} y={566} fontFamily={MONO} fontSize={18} fill={INK}>(M - x) ** 2  →  20 squared differences</text>
        <text x={102} y={606} fontFamily={MONO} fontSize={18} fill={INK}>.sum(axis=1)  →  one distance² per neuron</text>
      </g>
      <g opacity={barsP}>
        <circle cx={84} cy={652} r={7} fill={CORAL} />
        <text x={102} y={658} fontFamily={MONO} fontSize={18} fill={INK}>argmin(...)  →  j = {j}  (the BMU)</text>
        <text x={102} y={702} fontFamily={SANS} fontSize={18} fill={DIM}>the row with the smallest distance wins the competition</text>
      </g>
      <g opacity={eqP}>
        <Eq name="code_bmu" x={540} y={716} height={44} opacity={eqP} />
      </g>
      {/* plot */}
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} />
      <ChainLine plot={plot} M={M} r={5.5} ring={winnerP > 0 ? j : null} pulse={pulse} />
      <g opacity={linesP}>
        {M.map((p, i) => (
          <line key={i} x1={plot.X(x[0])} y1={plot.Y(x[1])} x2={plot.X(p[0])} y2={plot.Y(p[1])}
            stroke={i === j ? CORAL : DIM} strokeOpacity={i === j ? 0.85 : 0.18} strokeWidth={i === j ? 2.6 : 1} />
        ))}
      </g>
      <g opacity={xP}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={12} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 18} y={plot.Y(x[1]) - 14} text="x" size={20} color={BLUE} weight={700} anchor="start" />
      </g>
      <g opacity={winnerP}>
        <Chip x={1150} y={575} text={`BMU j = ${j}`} color={CORAL} opacity={winnerP} fontSize={18} />
      </g>
      {/* distance bars */}
      <g opacity={barsP}>
        <Label x={1650} y={282} text="distance² for each neuron" size={18} color={INK} weight={700} />
        {dists.map((d, i) => {
          const w = Math.max(3, (d / maxD) * 230);
          return (
            <g key={i}>
              <text x={1535} y={306 + i * 17} textAnchor="end" fontFamily={MONO} fontSize={11} fill={DIM}>{i}</text>
              <rect x={1544} y={296 + i * 17} width={w} height={12} rx={3}
                fill={i === j ? CORAL : "#7FA9B0"} opacity={i === j ? 1 : 0.7} />
            </g>
          );
        })}
        <Label x={1660} y={700} text="shortest bar = winner" size={17} color={CORAL} weight={700} opacity={winnerP} />
      </g>
      <Label x={1270} y={780} text="this is the same BMU rule as in Video 1" size={18} color={DIM} opacity={eqP} />
    </g>
  );
};

/* ------------------------------------------------------------ neighbours */
const Neighbours: SceneComp = ({ t, data }) => {
  const step = data.steps[8];
  const lines = [
    { text: "eps = 1.0 - t / total" },
    { text: "r = R0 * (1.0 - t / (total - 1))" },
    { text: "neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2" },
  ];
  const active: number[] = [];
  if (t < 6.6) active.push(0);
  else if (t < 13.6) active.push(1);
  else if (t < 20.4) active.push(2);
  else active.push(2);
  const p = clamp01((t - 0.4) / 34.6);
  const eps = 1 - p;
  const r = 2.0 * (1 - p);
  const j: number = step.j;
  const n = 20;
  const mx0 = 1080, mx1 = 1810, my = 600;
  const mx = (i: number) => mx0 + (i / (n - 1)) * (mx1 - mx0);
  const isN = (i: number) => Math.abs(i - j) <= r + 1e-9;
  const eqP = P(t, 0.4, 1.2);
  const distP = P(t, 13.6, 14.4);
  const maskP = P(t, 20.4, 21.2);
  return (
    <g>
      <rect x={50} y={235} width={990} height={280} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={72} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>SCHEDULES AND NEIGHBOURHOOD MASK</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const isAny = active.length > 0;
        const y = 306 + i * 54;
        return (
          <g key={i}>
            {isA ? <rect x={62} y={y - 30} width={966} height={44} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={62} y={y - 30} width={5} height={44} rx={2} fill={CORAL} /> : null}
            <text x={78} y={y} fontFamily={MONO} fontSize={19.5} fill={INK} opacity={isAny && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      <Eq name="code_sched" x={545} y={548} height={62} opacity={eqP} />
      {/* right panel */}
      <rect x={1060} y={240} width={790} height={520} rx={14} fill={PANEL} fillOpacity={0.6} stroke={INK} strokeOpacity={0.12} />
      <Label x={1455} y={278} text="schedules: linear decay over t / total" size={20} color={INK} weight={700} />
      <g opacity={eqP}>
        <Label x={1090} y={330} text={`eps = ${eps.toFixed(3)}`} size={19} color={CORAL} anchor="start" mono />
        <rect x={1300} y={314} width={500} height={13} rx={6} fill="#E4DED1" />
        <rect x={1300} y={314} width={500 * eps} height={13} rx={6} fill={CORAL} />
        <Label x={1090} y={378} text={`r = ${r.toFixed(3)}`} size={19} color={TEAL} anchor="start" mono />
        <rect x={1300} y={362} width={500} height={13} rx={6} fill="#E4DED1" />
        <rect x={1300} y={362} width={500 * (r / 2)} height={13} rx={6} fill={TEAL} />
      </g>
      {/* chain mask */}
      <Label x={1455} y={436} text="map chain: mask = (distance to BMU ≤ r)" size={20} color={INK} weight={700} opacity={distP} />
      <g opacity={distP}>
        {Array.from({ length: n - 1 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={INK} strokeOpacity={0.3} strokeWidth={1.6} />
        ))}
        {Array.from({ length: n }).map((_, i) => {
          const inside = isN(i);
          return (
            <g key={i}>
              <circle cx={mx(i)} cy={my} r={i === j ? 11 : 8}
                fill={i === j ? CORAL : inside ? "#7FA9B0" : PANEL}
                stroke={INK} strokeWidth={1.3} />
              {inside ? (
                <text x={mx(i)} y={my + 28} textAnchor="middle" fontFamily={MONO} fontSize={12} fill={TEAL}>True</text>
              ) : null}
            </g>
          );
        })}
        <g>
          <Label x={mx(Math.max(0, j - 2))} y={my - 80} text="|k−j| = 2" size={14} color={DIM} mono />
          <Label x={mx(Math.min(19, j + 2))} y={my - 80} text="2" size={14} color={DIM} mono />
          <Label x={mx(Math.max(0, j - 1))} y={my - 56} text="1" size={14} color={DIM} mono />
          <Label x={mx(Math.min(19, j + 1))} y={my - 56} text="1" size={14} color={DIM} mono />
          <Label x={mx(j)} y={my - 34} text="0 (winner)" size={14} color={CORAL} mono />
        </g>
        <Label x={1455} y={700} text={`inside the mask: ${Array.from({ length: n }).filter((_, i) => isN(i)).length} node(s) — only these are updated`}
          size={18} color={TEAL} />
        <Label x={1455} y={736} text="when r < 1, only the winner itself is selected" size={18} color={GOLD} opacity={r < 1 ? 1 : 0} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ update */
const Update: SceneComp = ({ t, data }) => {
  const step = data.steps[9]; // t = 2996
  const lines = [
    { text: "M[neighbours] += eps * (x - M[neighbours])" },
    { text: "t += 1" },
  ];
  const active = t < 20.2 ? [0] : [1];
  const plot = makePlot({ x: 1050, y: 245, w: 800, h: 395 }, DOM);
  const mb: number[][] = step.M_before;
  const ma: number[][] = step.M_after;
  const j: number = step.j;
  const nbrs: number[] = step.neighbours;
  const x: number[] = step.x;
  const moveP = P(t, 1.0, 5.4, easeInOut);
  const eqP = P(t, 6.8, 7.6);
  const sameP = P(t, 13.6, 14.4);
  const tP = P(t, 20.2, 21.0);
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const Mshown = t >= 13.6 ? mb.map((p, i) => {
    if (nbrs.includes(i)) return [lerp(p[0], ma[i][0], 1), lerp(p[1], ma[i][1], 1)];
    return p;
  }) : M;
  return (
    <g>
      <rect x={50} y={235} width={930} height={200} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={72} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>THE UPDATE LINE</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const y = 320 + i * 56;
        return (
          <g key={i}>
            {isA ? <rect x={62} y={y - 34} width={906} height={48} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={62} y={y - 34} width={5} height={48} rx={2} fill={CORAL} /> : null}
            <text x={78} y={y} fontFamily={MONO} fontSize={22} fill={INK} opacity={active.length && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      <Label x={515} y={480} text="only rows with neighbours == True change" size={18} color={DIM} opacity={P(t, 1.0, 1.8)} />
      <Label x={515} y={640} text={`this step: winner j = ${j}, ${nbrs.length} updated neurons (winner included), eps = ${step.eps.toFixed(2)}`}
        size={19} color={INK} mono opacity={P(t, 0.8, 1.6)} />
      <g opacity={sameP}>
        <Chip x={515} y={704} text="unchanged neurons keep their old weights" color={DIM} opacity={sameP} fontSize={19} />
      </g>
      <g opacity={tP}>
        <Chip x={515} y={754} text={`t: ${step.t}  →  ${step.t + 1}   (next sample)`} color={CORAL} opacity={tP} fontSize={19} />
      </g>
      {/* plot */}
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} />
      {/* arrows */}
      {nbrs.map((i) => {
        const p0 = mb[i], p1 = ma[i];
        if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.003) return null;
        return (
          <line key={i} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
            stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.2 : 2.2} opacity={P(t, 0.8, 1.4) * (1 - 0.3 * sameP)} />
        );
      })}
      <ChainLine plot={plot} M={Mshown} r={6}
        ring={j} pulse={pulse}
        selected={nbrs.filter((i) => i !== j)}
        colorAt={(i) => (!nbrs.includes(i) && sameP > 0 ? "#CFC9BC" : "")} />
      {/* x */}
      <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={12} fill={BLUE} stroke={INK} strokeWidth={2} opacity={P(t, 0.6, 1.2)} />
      <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 14} text="x" size={20} color={BLUE} weight={700} anchor="start" opacity={P(t, 0.6, 1.2)} />
      <Label x={1450} y={686} text="Updated neurons move toward x, scaled by eps and the neighbourhood" size={18} color={DIM} opacity={P(t, 0.9, 1.7)} />
      <g opacity={eqP}>
        <Eq name="code_update" x={1450} y={706} height={44} opacity={eqP} />
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ snapshot loop animation */
const LoopAnim: SceneComp = ({ t, data }) => {
  const p = P(t, 1.0, 20.0, lin);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 920, y: 245, w: 930, h: 395 }, DOM);
  const lines = [
    { text: "    if snapshots is not None:" },
    { text: "        snapshots[epoch] = M.copy()" },
    { text: "return M" },
  ];
  const active: number[] = [];
  if (t < 6.4) active.push(0, 1);
  else if (t < 12.6) active.push(0, 1);
  else if (t < 19.2) active.push(2);
  else active.push(0, 1, 2);
  const barX = 960, barW = 850, barY = 700;
  return (
    <g>
      <rect x={50} y={235} width={800} height={190} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={72} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>END OF EPOCH + RETURN VALUE</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const y = 312 + i * 46;
        return (
          <g key={i}>
            {isA ? <rect x={62} y={y - 28} width={776} height={38} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={62} y={y - 28} width={5} height={38} rx={2} fill={CORAL} /> : null}
            <text x={78} y={y} fontFamily={MONO} fontSize={19} fill={INK} opacity={active.length && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      <g opacity={P(t, 6.6, 7.4)}>
        <Label x={450} y={510} text="the two loops repeat this block 6000 times" size={20} color={INK} weight={700} />
        <Label x={450} y={552} text="outer loop: 40 epochs · inner loop: 150 samples" size={18} color={DIM} />
        <Label x={450} y={600} text="return M gives the trained weight vectors" size={20} color={CORAL} weight={700} opacity={P(t, 12.6, 13.4)} />
      </g>
      <g opacity={P(t, 19.2, 20.0)}>
        <Chip x={450} y={664} text="trained chain: nodes ordered along the V" color={TEAL} opacity={P(t, 19.2, 20.0)} fontSize={19} />
      </g>
      <Label x={450} y={738} text="colour = position along the chain (node 0 → 19)" size={17} color={DIM} opacity={P(t, 2.0, 2.8)} />
      {/* plot */}
      <Label x={1385} y={232} text="Feature space: chain during training (actual snapshots)" size={19} color={INK} weight={700} />
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} />
      <ChainLine plot={plot} M={snap.M} r={5.5} />
      <rect x={barX} y={barY} width={barW} height={11} rx={5} fill="#E4DED1" />
      <rect x={barX} y={barY} width={barW * p} height={11} rx={5} fill={CORAL} />
      {[10, 20, 30].map((ep) => (
        <text key={ep} x={barX + barW * (ep / 40)} y={barY + 28} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={DIM}>
          ep {ep}
        </text>
      ))}
      <Label x={1385} y={770} text={`epoch ${snap.epoch} / 40   ·   step ${snap.t} / 6000   ·   alpha = ${snap.eps.toFixed(2)}, r = ${snap.r.toFixed(2)}`}
        size={17} color={DIM} mono />
    </g>
  );
};

/* ------------------------------------------------------------ colour example */
const Colour: SceneComp = ({ t }) => {
  const lines = [
    { text: "Q = 12" },
    { text: "node_c = np.array([[i, j] for i in range(Q) for j in range(Q)], float)" },
    { text: "colours = rng.uniform(0.0, 1.0, size=(500, 3))" },
    { text: "C0 = rng.uniform(0.0, 1.0, size=(Q * Q, 3))" },
    { text: "C = som(colours, C0, epochs=30, R0=6.0, node=node_c)" },
    { text: "ax.imshow(M.reshape(Q, Q, 3), interpolation=\"nearest\")" },
  ];
  const active: number[] = [];
  if (t < 7.6) active.push(0, 1, 2, 3, 4);
  else if (t < 14.8) active.push(5);
  else if (t < 21.8) active.push(5);
  else active.push(4, 5);
  const n0 = P(t, 7.6, 8.6);
  const n1 = P(t, 14.8, 15.6);
  const n2 = P(t, 21.8, 22.6);
  const finalOp = P(t, 10.0, 11.0);
  return (
    <g>
      <rect x={40} y={235} width={1060} height={380} rx={14} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
      <text x={62} y={262} fontFamily={MONO} fontSize={14} fill={TEAL} letterSpacing={1.2}>COLOUR EXAMPLE — SAME som() FUNCTION</text>
      {lines.map((ln, i) => {
        const isA = active.includes(i);
        const isAny = active.length > 0;
        const y = 304 + i * 46;
        return (
          <g key={i}>
            {isA ? <rect x={52} y={y - 28} width={1036} height={38} rx={6} fill={CORAL} fillOpacity={0.12} /> : null}
            {isA ? <rect x={52} y={y - 28} width={5} height={38} rx={2} fill={CORAL} /> : null}
            <text x={68} y={y} fontFamily={MONO} fontSize={19} fill={INK} opacity={isAny && !isA ? 0.5 : 1} xmlSpace="preserve">{ln.text}</text>
          </g>
        );
      })}
      {/* notes */}
      <rect x={40} y={632} width={1060} height={140} rx={14} fill={PANEL} fillOpacity={0.65} stroke={INK} strokeOpacity={0.1} />
      <Label x={70} y={672} text="Q = 12 → 144 neurons, each with a 3-D RGB weight vector" size={19} color={DIM} anchor="start" opacity={P(t, 0.4, 1.2)} />
      <Label x={70} y={708} text="reshape: 144 × 3  →  12 × 12 × 3 image array" size={19} color={TEAL} anchor="start" opacity={n0} />
      <Label x={70} y={744} text="interpolation='nearest': each cell shows its exact RGB value, no blending" size={19} color={INK} anchor="start" opacity={n1} />
      {/* right: reshape diagram */}
      <g opacity={P(t, 0.4, 1.2)}>
        <rect x={1130} y={245} width={710} height={520} rx={14} fill={PANEL} fillOpacity={0.6} stroke={INK} strokeOpacity={0.12} />
        <Label x={1485} y={282} text="C: 144 RGB weight vectors → 12 × 12 colour map" size={19} color={INK} weight={700} />
        <Label x={1240} y={322} text="random initial C0" size={17} color={DIM} />
        <Label x={1630} y={322} text="trained result C" size={17} color={CORAL} weight={700} opacity={finalOp} />
        <g opacity={P(t, 0.8, 1.8)}>
          <Grid12 M={colorData.C0} x={1160} y={340} cell={13} />
        </g>
        <g opacity={finalOp}>
          <Grid12 M={colorData.final} x={1458} y={340} cell={31} stroke={n1 > 0.3 ? "#FFFFFF" : "#00000022"} />
        </g>
        <g opacity={n0}>
          <line x1={1338} y1={430} x2={1428} y2={430} stroke={CORAL} strokeWidth={3} />
          <polygon points="1428,422 1444,430 1428,438" fill={CORAL} />
          <text x={1382} y={480} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={CORAL}>reshape</text>
        </g>
        <g opacity={n1}>
          <Chip x={1600} y={748} text="exact RGB values · no blending" color={TEAL} opacity={n1} fontSize={17} />
        </g>
        <g opacity={n2}>
          <Label x={1485} y={712} text="C.reshape(12, 12, 3) — the course output, unchanged" size={18} color={INK} />
        </g>
      </g>
    </g>
  );
};

/* ------------------------------------------------------------ wrap-up */
const Wrap: SceneComp = ({ t }) => {
  const rows = [
    { y: 290, title: "1 · BMU", eq: "code_bmu", code: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))", at: 0.8 },
    { y: 430, title: "2 · Neighbourhood", eq: null, formula: "‖node − node[j]‖² ≤ r²", code: "neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2", at: 3.8 },
    { y: 570, title: "3 · Update", eq: "code_update", code: "M[neighbours] += eps * (x - M[neighbours])", at: 6.8 },
  ];
  const endOp = P(t, 9.0, 9.8);
  return (
    <g>
      {rows.map((row, i) => {
        const op = P(t, row.at, row.at + 0.7);
        return (
          <g key={i} opacity={op}>
            <rect x={80} y={row.y} width={1760} height={116} rx={14} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
            <text x={116} y={row.y + 68} fontFamily={SANS} fontSize={26} fontWeight={700} fill={CORAL}>{row.title}</text>
            {row.eq ? (
              <Eq name={row.eq} x={710} y={row.y + 36} height={42} opacity={op} />
            ) : (
              <text x={760} y={row.y + 68} textAnchor="middle" fontFamily={SANS} fontSize={28} fill={INK}>{row.formula}</text>
            )}
            <rect x={1090} y={row.y + 26} width={720} height={64} rx={10} fill={INK} fillOpacity={0.06} stroke={INK} strokeOpacity={0.12} />
            <text x={1110} y={row.y + 66} fontFamily={MONO} fontSize={18} fill={INK} xmlSpace="preserve">{row.code}</text>
          </g>
        );
      })}
      <g opacity={endOp}>
        <Label x={960} y={748} text="winner = argmin  ·  cooperation = map-distance mask  ·  learning = weighted move toward x" size={21} color={TEAL} weight={700} />
      </g>
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, setup: Setup, loops: Loops, bmu: Bmu, neighbours: Neighbours,
  update: Update, loop_anim: LoopAnim, colour: Colour, wrap: Wrap,
};
