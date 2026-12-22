import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, snapAt, CodeView,
} from "../lib";
import { MeshPlot, MapGrid5, Gauge } from "../widgets";
import { SceneComp } from "../VideoFrame";

const DOM = { xmin: -0.08, xmax: 1.08, ymin: -0.08, ymax: 1.08 };
const lin = (x: number) => x;

const Title: SceneComp = ({ t }) => {
  const lines = [
    { text: "def som_gaussian(X, M, node, epochs=35," },
    { text: "                 alpha0=0.35, alpha1=0.04," },
    { text: "                 sigma0=2.5, sigma1=0.35," },
    { text: "                 seed=0, snapshots=None):" },
    { text: "    map_dist2 = ((node - node[j]) ** 2).sum(axis=1)" },
    { text: "    h = np.exp(-map_dist2 / (2.0 * sigma ** 2))" },
    { text: "    M += (alpha * h)[:, None] * (x - M)" },
  ];
  const active = Math.floor(clamp01(t / 6.2) * 7);
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={60} fontWeight={700} fill={INK}>
        Python Implementation of the Two-Dimensional SOM
      </text>
      <text x={960} y={348} textAnchor="middle" fontFamily={SANS} fontSize={27} fill={TEAL}>
        From the Gaussian neighbourhood equation to som_gaussian()
      </text>
      <g opacity={P(t, 0.3, 1.1)}>
        <rect x={220} y={410} width={1480} height={390} rx={16} fill={PANEL} fillOpacity={0.86} stroke={INK} strokeOpacity={0.14} />
        {lines.map((ln, i) => (
          <g key={i}>
            {active === i ? <rect x={242} y={438 + i * 50} width={1436} height={42} rx={6} fill={CORAL} fillOpacity={0.13} /> : null}
            <text x={260} y={468 + i * 50} fontFamily={MONO} fontSize={23} fill={active === i ? INK : DIM} xmlSpace="preserve">{ln.text}</text>
          </g>
        ))}
      </g>
    </g>
  );
};

/* data and grid setup */
const Setup: SceneComp = ({ t, data }) => {
  const lines = [
    { text: "rng = np.random.default_rng(7)" },
    { text: "X_mesh = rng.uniform(0.0, 1.0, size=(220, 2))" },
    { text: "" },
    { text: "q = 5" },
    { text: "node_mesh = np.array(" },
    { text: "    [[i, j] for i in range(q) for j in range(q)], float)" },
    { text: "axis = np.linspace(0.2, 0.8, q)" },
    { text: "M0_mesh = np.array(" },
    { text: "    [[x, y] for y in axis for x in axis], dtype=float)" },
  ];
  const active: number[] = [];
  if (t < 12) active.push(0, 1);
  else if (t < 22) active.push(3, 4, 5);
  else if (t < 30) active.push(6, 7, 8);
  else active.push(3, 4, 5, 7, 8);
  const plot = makePlot({ x: 1170, y: 390, w: 690, h: 420 }, DOM);
  return (
    <g>
      <CodeView x={40} y={215} w={1100} lines={lines} active={active} fontSize={21} lineHeight={39} title="DATA AND 5×5 MAP SETUP" />
      <Label x={500} y={700} text="X_mesh: 220 points in the unit square" size={23} color={INK} weight={700} opacity={P(t, 10.0, 11.0)} />
      <Label x={500} y={746} text="node_mesh (25×2): fixed map coordinates" size={23} color={TEAL} mono opacity={P(t, 14.0, 15.0)} />
      <Label x={500} y={792} text="M0_mesh (25×2): initial prototypes in feature space" size={23} color={CORAL} mono opacity={P(t, 26.0, 27.0)} />
      <Label x={500} y={838} text="node and M are different: map coordinates vs feature vectors" size={22} color={CORAL} weight={700} opacity={P(t, 34.0, 35.0)} />
      <Label x={1515} y={250} text="Seed 7: 220 uniform points" size={24} color={INK} weight={700} />
      <Label x={1515} y={298} text="axis = linspace(0.2, 0.8, 5)" size={22} color={DIM} mono opacity={P(t, 24.0, 25.0)} />
      <Label x={1515} y={340} text="row index i · column index j" size={22} color={DIM} opacity={P(t, 18.0, 19.0)} />
      <g opacity={P(t, 5.0, 6.0)}>
        <PlotPanel plot={plot} labels={false} />
        {data.X.map((pt: number[], i: number) => (
          <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3.4} fill={TEAL} opacity={0.45} />
        ))}
        <MeshPlot plot={plot} M={data.M0} node={data.node} r={5} />
      </g>
      <Label x={1515} y={848} text="Initial mesh covers only the centre" size={22} color={CORAL} weight={700} opacity={P(t, 12.0, 13.0)} />
    </g>
  );
};

const GaussianFunc: SceneComp = ({ t }) => {
  const lines = [
    { text: "def som_gaussian(X, M, node, epochs=35," },
    { text: "                 alpha0=0.35, alpha1=0.04," },
    { text: "                 sigma0=2.5, sigma1=0.35," },
    { text: "                 seed=0, snapshots=None):" },
    { text: "    rng = np.random.default_rng(seed)" },
    { text: "    M = M.copy()" },
    { text: "    total = epochs * len(X)" },
    { text: "    t = 0" },
    { text: "    for epoch in range(epochs):" },
    { text: "        for _ in range(len(X)):" },
    { text: "            ...  # one Gaussian update" },
  ];
  const active: number[] = t < 7 ? [0, 1, 2, 3] : t < 14 ? [5] : t < 21 ? [6] : [8, 9];
  const p = clamp01((t - 18.0) / 10.0);
  const epoch = Math.min(34, Math.floor(p * 35));
  const sample = Math.min(219, Math.floor((p * 35 % 1) * 220));
  return (
    <g>
      <CodeView x={40} y={210} w={1140} lines={lines} active={active} fontSize={22} lineHeight={42} title="THE som_gaussian() FUNCTION" />
      <g opacity={P(t, 1.0, 1.8)}>
        <rect x={1230} y={230} width={620} height={140} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.14} />
        <Label x={1540} y={272} text="defaults = notebook values" size={24} color={INK} weight={700} />
        <Label x={1540} y={316} text="epochs 35 · α 0.35→0.04 · σ 2.5→0.35" size={22} color={DIM} mono />
      </g>
      <g opacity={P(t, 12.0, 13.0)}>
        <rect x={1230} y={400} width={620} height={120} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.14} />
        <Label x={1540} y={444} text="M = M.copy() protects the input" size={23} color={CORAL} weight={700} />
        <Label x={1540} y={488} text="same structure as the hard-radius function" size={21} color={DIM} />
      </g>
      <g opacity={P(t, 16.0, 17.0)}>
        <rect x={1230} y={550} width={620} height={110} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.14} />
        <Label x={1540} y={594} text="total = 35 × 220 = 7700 updates" size={25} color={INK} weight={700} mono />
        <Label x={1540} y={636} text="35 epochs · 220 samples per epoch" size={22} color={DIM} />
      </g>
      <g opacity={P(t, 20.0, 21.0)}>
        <rect x={1230} y={690} width={620} height={170} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.14} />
        <rect x={1260} y={714} width={560} height={54} rx={10} fill={CORAL} fillOpacity={0.12} stroke={CORAL} strokeOpacity={0.45} />
        <text x={1282} y={748} fontFamily={MONO} fontSize={22} fill={INK}>outer: epoch = {String(epoch).padStart(2, "0")} / 34</text>
        <rect x={1300} y={786} width={520} height={54} rx={10} fill={TEAL} fillOpacity={0.12} stroke={TEAL} strokeOpacity={0.45} />
        <text x={1322} y={820} fontFamily={MONO} fontSize={22} fill={INK}>inner: sample = {String(sample).padStart(3, "0")} / 219</text>
      </g>
    </g>
  );
};

/* BMU and schedules */
const BmuSched: SceneComp = ({ t, data }) => {
  const step = data.steps[8] ?? data.steps[0];
  const lines = [
    { text: "x = X[rng.integers(len(X))]" },
    { text: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
    { text: "" },
    { text: "progress = t / max(total - 1, 1)" },
    { text: "alpha = alpha0 + (alpha1 - alpha0) * progress" },
    { text: "sigma = sigma0 + (sigma1 - sigma0) * progress" },
  ];
  const active: number[] = t < 8 ? [0] : t < 16 ? [1] : t < 22 ? [3] : t < 28 ? [4] : [5];
  const plot = makePlot({ x: 1000, y: 250, w: 820, h: 470 }, DOM);
  const x: number[] = step.x, j: number = step.j, M: number[][] = step.M_before;
  const xIn = P(t, 0.6, 1.4), bmuIn = P(t, 8.0, 9.0);
  return (
    <g>
      <CodeView x={40} y={220} w={930} lines={lines} active={active} fontSize={22} lineHeight={44} title="SAMPLE, BMU AND SCHEDULES" />
      <Label x={505} y={580} text={`this real step: t = ${step.t}`} size={23} color={DIM} mono opacity={P(t, 3.0, 4.0)} />
      <g opacity={P(t, 2.0, 3.0)}>
        <Eq name="code_bmu" x={505} y={630} height={50} anchor="middle" />
      </g>
      <g opacity={P(t, 20.0, 21.0)}>
        <Eq name="code_sched_gauss" x={505} y={720} height={58} anchor="middle" />
      </g>
      <Label x={505} y={848} text="progress grows from 0 to 1; at the last update α = α1 and σ = σ1" size={22} color= {TEAL} opacity={P(t, 24.0, 25.0)} />
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3} fill={TEAL} opacity={0.28} />
      ))}
      <MeshPlot plot={plot} M={M} node={data.node} r={5} ring={bmuIn > 0 ? j : null} pulse={0} />
      <g opacity={xIn}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={11} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 12} text="x" size={23} color={BLUE} weight={700} anchor="start" />
      </g>
      <g opacity={bmuIn}>
        {M.map((p, i) => (
          <line key={i} x1={plot.X(x[0])} y1={plot.Y(x[1])} x2={plot.X(p[0])} y2={plot.Y(p[1])}
            stroke={i === j ? CORAL : DIM} strokeOpacity={i === j ? 0.85 : 0.1} strokeWidth={i === j ? 2.8 : 1} />
        ))}
        <Chip x={1410} y={760} text={`BMU j = ${j}`} color={CORAL} fontSize={24} />
      </g>
      <g opacity={P(t, 30.0, 31.0)}>
        <Gauge x={1040} y={800} w={740} label="α(t)" value={step.alpha.toFixed(3)} frac={step.alpha / 0.35} color={CORAL} />
        <Gauge x={1040} y={850} w={740} label="σ(t)" value={`${step.sigma.toFixed(2)} cells`} frac={step.sigma / 2.5} color={TEAL} />
      </g>
    </g>
  );
};

/* map distances and h */
const GaussH: SceneComp = ({ t, data }) => {
  const step = data.steps[8] ?? data.steps[0];
  const lines = [
    { text: "map_dist2 = ((node - node[j]) ** 2).sum(axis=1)" },
    { text: "h = np.exp(-map_dist2 / (2.0 * sigma ** 2))" },
  ];
  const active: number[] = t < 16 ? [0] : [1];
  const j: number = step.j, h: number[] = step.h;
  return (
    <g>
      <CodeView x={40} y={220} w={1080} lines={lines} active={active} fontSize={23} lineHeight={50} title="MAP DISTANCES AND GAUSSIAN WEIGHTS" />
      <g opacity={P(t, 0.8, 1.8)}>
        <Eq name="code_h" x={580} y={438} height={88} anchor="middle" />
      </g>
      <Label x={580} y={584} text={`this real step: winner j = ${j}, σ = ${step.sigma.toFixed(2)}`} size={23} color={CORAL} weight={700} />
      <Label x={580} y={634} text="node − node[j] gives the map offset of every cell" size={22} color={DIM} opacity={P(t, 4.0, 5.0)} />
      <Label x={580} y={682} text="h is one column vector: one weight per prototype" size={22} color={DIM} opacity={P(t, 18.0, 19.0)} />
      <Label x={580} y={730} text="no Boolean mask: every weight is a positive number" size={23} color={TEAL} weight={700} opacity={P(t, 22.0, 23.0)} />
      <Label x={1440} y={236} text="Actual Gaussian weights h on the 5×5 grid" size={24} color={INK} weight={700} />
      <MapGrid5 x={1235} y={296} cell={82} winner={j} weights={h} labels />
      <Label x={1440} y={790} text="winner weight = 1.00" size={22} color={CORAL} weight={700} />
      <Label x={1440} y={834} text="far cells still receive small positive weights" size={22} color={DIM} />
    </g>
  );
};

/* update */
const Update: SceneComp = ({ t, data }) => {
  const step = data.steps[8] ?? data.steps[0];
  const lines = [
    { text: "M += (alpha * h)[:, None] * (x - M)" },
    { text: "t += 1" },
  ];
  const active = t < 14 ? [0] : [1];
  const plot = makePlot({ x: 1010, y: 250, w: 820, h: 470 }, DOM);
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const j: number = step.j, h: number[] = step.h, x: number[] = step.x;
  const moveP = P(t, 1.0, 5.0, easeInOut);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <CodeView x={40} y={220} w={930} lines={lines} active={active} fontSize={23} lineHeight={54} title="VECTORISED GAUSSIAN UPDATE" />
      <g opacity={P(t, 4.0, 5.0)}>
        <Eq name="code_update_gauss" x={505} y={430} height={52} anchor="middle" />
      </g>
      <Label x={505} y={570} text="alpha * h is a column vector with one value per prototype" size={23} color={DIM} />
      <Label x={505} y={614} text="(x - M) has shape 25×2, so every row moves toward x" size={23} color={DIM} />
      <Label x={505} y={664} text="each row is scaled by its own Gaussian weight h_i" size={23} color= {CORAL} />
      <g opacity={P(t, 10.0, 11.0)}>
        <Chip x={505} y={740} text="all 25 prototypes move on every update" color= {TEAL} fontSize={24} />
      </g>
      <Label x={505} y={810} text={`t: ${step.t} → ${step.t + 1}   ·   α = ${step.alpha.toFixed(3)}   ·   σ = ${step.sigma.toFixed(2)}`} size={22} color= {INK} mono />
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3} fill={TEAL} opacity={0.28} />
      ))}
      {h.map((w, i) => (
        <line key={i} x1={plot.X(mb[i][0])} y1={plot.Y(mb[i][1])} x2={plot.X(ma[i][0])} y2={plot.Y(ma[i][1])}
          stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.2 : 1.8} opacity={P(t, 0.8, 1.6) * (0.35 + 0.65 * w)} />
      ))}
      <MeshPlot plot={plot} M={M} node={data.node} r={5.5} ring={j} pulse={pulse} />
      <g opacity={P(t, 0.6, 1.2)}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={11} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 12} text="x" size={23} color={BLUE} weight={700} anchor="start" />
      </g>
    </g>
  );
};

/* snapshots and result */
const LoopSnapshots: SceneComp = ({ t, data }) => {
  const p = P(t, 0.8, 17.0, lin);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 950, y: 250, w: 900, h: 480 }, DOM);
  const lines = [
    { text: "    if snapshots is not None:" },
    { text: "        snapshots[epoch] = M.copy()" },
    { text: "return M" },
  ];
  const active = t < 8 ? [0, 1] : t < 14 ? [2] : [0, 1, 2];
  return (
    <g>
      <CodeView x={40} y={220} w={840} lines={lines} active={active} fontSize={22} lineHeight={46} title="END OF EPOCH + RETURN VALUE" />
      <Label x={460} y={470} text="snapshots stores the 25 prototypes after each epoch" size={23} color={INK} weight={700} />
      <Label x={460} y={520} text="the mesh is drawn from real saved arrays" size={23} color= {DIM} />
      <g opacity={P(t, 6.0, 6.8)}>
        <Label x={460} y={590} text="edges connect row and column neighbours only" size={22} color= {TEAL} />
        <Label x={460} y={634} text="no diagonal connections are drawn" size={22} color={DIM} />
      </g>
      <Label x={460} y={730} text="same Gaussian code → verified mesh expansion" size={24} color={CORAL} weight={700} opacity={P(t, 10.0, 11.0)} />
      <Label x={1400} y={232} text="Actual snapshots from the seed-0 training run" size={24} color={INK} weight={700} />
      <PlotPanel plot={plot} labels={false} />
      {data.X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={3} fill={TEAL} opacity={0.3} />
      ))}
      <MeshPlot plot={plot} M={snap.M} node={data.node} r={5} />
      <Label x={1400} y={808} text={`epoch ${snap.epoch} / 35   ·   t = ${snap.t} / 7700`} size={22} color={DIM} mono />
      <Gauge x={1040} y={838} w={360} label="α" value={snap.alpha.toFixed(3)} frac={snap.alpha / 0.35} color={CORAL} />
      <Gauge x={1480} y={838} w={360} label="σ" value={snap.sigma.toFixed(2)} frac={snap.sigma / 2.5} color= {TEAL} />
    </g>
  );
};

const Wrap: SceneComp = ({ t }) => {
  const rows = [
    { y: 250, title: "1 · BMU", formula: "j = argmin ‖M_i − x‖²", code: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
    { y: 420, title: "2 · Neighbourhood", formula: "h = exp(−‖node − node[j]‖² / 2σ²)", code: "h = np.exp(-map_dist2 / (2.0 * sigma ** 2))" },
    { y: 590, title: "3 · Update", formula: "M ← M + (α h)[:, None] (x − M)", code: "M += (alpha * h)[:, None] * (x - M)" },
  ];
  return (
    <g>
      {rows.map((row, i) => {
        const op = P(t, 0.5 + i * 2.2, 1.2 + i * 2.2);
        return (
          <g key={i} opacity={op}>
            <rect x={70} y={row.y} width={1780} height={140} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
            <text x={110} y={row.y + 84} fontFamily={SANS} fontSize={27} fontWeight={700} fill={CORAL}>{row.title}</text>
            <text x={760} y={row.y + 84} textAnchor="middle" fontFamily={SANS} fontSize={27} fill={INK}>{row.formula}</text>
            <rect x={1120} y={row.y + 38} width={700} height={66} rx={10} fill={INK} fillOpacity={0.06} stroke={INK} strokeOpacity={0.12} />
            <text x={1140} y={row.y + 82} fontFamily={MONO} fontSize={17} fill={INK} xmlSpace="preserve">{row.code}</text>
          </g>
        );
      })}
      <Label x={960} y={820} text="Gaussian SOM: same BMU and loops, smooth exponential weights instead of a mask" size={24} color= {TEAL} weight={700} opacity={P(t, 7.5, 8.3)} />
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, setup: Setup, gaussian_func: GaussianFunc, bmu_sched: BmuSched,
  gauss_h: GaussH, update: Update, loop_snapshots: LoopSnapshots, wrap: Wrap,
};
