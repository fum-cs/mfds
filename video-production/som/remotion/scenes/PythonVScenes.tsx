import React from "react";
import { INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import {
  clamp01, lerp, easeInOut, P, makePlot, PlotPanel, Eq, Chip, Label,
  chainColor, snapAt, CodeView,
} from "../lib";
import { VCloud, VChain } from "../widgets";
import { SceneComp } from "../VideoFrame";

const DOM = { xmin: -1.25, xmax: 1.25, ymin: -0.2, ymax: 1.2 };
const lin = (x: number) => x;

const Title: SceneComp = ({ t }) => {
  const lines = [
    { text: "def som(X, M, epochs=40, R0=2.0, seed=0, node=None, snapshots=None):" },
    { text: "    ..." },
    { text: "    j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
    { text: "    neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2" },
    { text: "    M[neighbours] += eps * (x - M[neighbours])" },
    { text: "    return M" },
  ];
  const active = Math.floor(clamp01(t / 6.2) * 6);
  return (
    <g>
      <text x={960} y={292} textAnchor="middle" fontFamily={SANS} fontSize={64} fontWeight={700} fill={INK}>
        Python Implementation of the V-Shaped SOM
      </text>
      <text x={960} y={348} textAnchor="middle" fontFamily={SANS} fontSize={28} fill={TEAL}>
        Connecting each SOM equation to its Python code
      </text>
      <g opacity={P(t, 0.3, 1.1)}>
        <rect x={290} y={420} width={1340} height={370} rx={16} fill={PANEL} fillOpacity={0.85} stroke={INK} strokeOpacity={0.14} />
        {lines.map((ln, i) => (
          <g key={i}>
            {active === i ? <rect x={312} y={446 + i * 50} width={1296} height={42} rx={6} fill={CORAL} fillOpacity={0.13} /> : null}
            <text x={330} y={476 + i * 50} fontFamily={MONO} fontSize={24} fill={active === i ? INK : DIM} xmlSpace="preserve">{ln.text}</text>
          </g>
        ))}
      </g>
    </g>
  );
};

/* data generation */
const Setup: SceneComp = ({ t, data }) => {
  const lines = [
    { text: "rng = np.random.default_rng(2)" },
    { text: "u = rng.uniform(0.0, 1.0, 150)" },
    { text: "side = rng.integers(0, 2, 150) * 2 - 1" },
    { text: "Xv = np.c_[side * u, u] + rng.normal(0.0, 0.05, (150, 2))" },
    { text: "" },
    { text: "n_nodes = 11" },
    { text: "node_v = np.c_[np.arange(n_nodes), np.zeros(n_nodes)]" },
    { text: "M0_v = np.c_[np.linspace(0.0, 1.0, n_nodes) - .5," },
    { text: "             np.full(n_nodes, 0.5)]" },
  ];
  const active: number[] = [];
  if (t < 17) active.push(0, 1, 2, 3);
  else if (t < 25) active.push(5, 6);
  else if (t < 34) active.push(7, 8);
  const plot = makePlot({ x: 1120, y: 400, w: 730, h: 400 }, DOM);
  return (
    <g>
      <CodeView x={40} y={215} w={1040} lines={lines} active={active} fontSize={20} lineHeight={37} title="V-SHAPED DATA AND 1-D MAP" />
      <Label x={480} y={690} text="node_v (11×2) = fixed 1-D map coordinates" size={22} color={TEAL} mono opacity={P(t, 27.0, 28.0)} />
      <Label x={480} y={736} text="M0_v (11×2) = initial prototypes in feature space" size={22} color={CORAL} mono opacity={P(t, 27.0, 28.0)} />
      <Label x={480} y={784} text="M0_v lies in the same 2-D feature space as Xv" size={22} color={DIM} opacity={P(t, 32.0, 33.0)} />
      <Label x={480} y={832} text="node_v never moves · M0_v is updated during training" size={21} color={DIM} opacity={P(t, 35.0, 36.0)} />
      <Label x={1430} y={250} text="150 observations form an upright V" size={24} color={INK} weight={700} opacity={P(t, 0.5, 1.4)} />
      <Label x={1430} y={296} text="u = height along an arm" size={22} color={DIM} opacity={P(t, 3.0, 3.8)} />
      <Label x={1430} y={336} text="side = +1 right arm · −1 left arm" size={22} color={DIM} opacity={P(t, 6.0, 6.8)} />
      <PlotPanel plot={plot} labels={false} opacity={P(t, 1.2, 2.2)} />
      <g opacity={P(t, 1.2, 2.2)}>
        <VCloud plot={plot} X={data.X} opacity={0.5} />
        <VChain plot={plot} M={data.M0} r={5.5} />
      </g>
      <Label x={1485} y={846} text="M0_v is horizontal at x₂ = 0.5 in feature space" size={22} color={CORAL} weight={700} opacity={P(t, 9.0, 10.0)} />
    </g>
  );
};

/* initial map vs weights */
const Initial: SceneComp = ({ t, data }) => {
  const n = data.node.length as number;
  const mx0 = 140, mx1 = 820, my = 300;
  const mx = (i: number) => mx0 + (i / (n - 1)) * (mx1 - mx0);
  const plot = makePlot({ x: 960, y: 300, w: 860, h: 400 }, DOM);
  return (
    <g>
      <Label x={460} y={232} text="Map space: node_v (fixed 1-D topology)" size={25} color={INK} weight={700} />
      {Array.from({ length: n - 1 }).map((_, i) => (
        <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={BLUE} strokeOpacity={0.45} strokeWidth={2.4} />
      ))}
      {Array.from({ length: n }).map((_, i) => (
        <circle key={i} cx={mx(i)} cy={my} r={i === 4 ? 13 : 9.5}
          fill={i === 4 ? "#7FA9C9" : i === 3 || i === 5 ? "#A9C6D9" : BLUE}
          stroke={i === 4 ? CORAL : INK} strokeWidth={i === 4 ? 3 : 1.5} />
      ))}
      <text x={mx(0)} y={my + 34} textAnchor="start" fontFamily={MONO} fontSize={19} fill={DIM}>0</text>
      <text x={mx(n - 1)} y={my + 34} textAnchor="end" fontFamily={MONO} fontSize={19} fill={DIM}>{n - 1}</text>
      <Label x={460} y={376} text="indices 0 … 10 fixed forever · chain order defines neighbours" size={21} color={DIM} />
      <rect x={70} y={420} width={820} height={390} rx={14} fill={PANEL} fillOpacity={0.82} stroke={INK} strokeOpacity={0.12} />
      <Label x={100} y={458} text="Three objects, two roles" size={24} color={INK} weight={700} anchor="start" />
      {/* node_v legend row */}
      <g opacity={P(t, 8.0, 8.8)}>
        <line x1={108} y1={514} x2={178} y2={514} stroke={BLUE} strokeOpacity={0.5} strokeWidth={2.4} />
        {[108, 132, 156, 178].map((x, i) => <circle key={i} cx={x} cy={514} r={6} fill={BLUE} stroke={INK} strokeWidth={1.2} />)}
        <text x={205} y={510} fontFamily={MONO} fontSize={21} fill={TEAL} fontWeight={700}>node_v (11×2): fixed 1-D map coordinates</text>
        <text x={205} y={544} fontFamily={SANS} fontSize={20} fill={DIM}>Defines chain order and neighbours. Never changes during training.</text>
      </g>
      {/* Xv legend row */}
      <g opacity={P(t, 12.0, 12.8)}>
        <circle cx={128} cy={606} r={7} fill={TEAL} opacity={0.65} />
        <circle cx={154} cy={596} r={7} fill={TEAL} opacity={0.65} />
        <circle cx={180} cy={612} r={7} fill={TEAL} opacity={0.65} />
        <text x={205} y={602} fontFamily={MONO} fontSize={21} fill={INK} fontWeight={700}>Xv (150×2): observed data points</text>
        <text x={205} y={636} fontFamily={SANS} fontSize={20} fill={DIM}>Drawn in the 2-D feature space (green dots).</text>
      </g>
      {/* M0_v legend row */}
      <g opacity={P(t, 16.0, 16.8)}>
        <line x1={108} y1={700} x2={178} y2={700} stroke="#8C3B26" strokeWidth={2.4} />
        {[108, 132, 156, 178].map((x, i) => <circle key={i} cx={x} cy={700} r={6.5} fill={CORAL} stroke={INK} strokeWidth={1.2} />)}
        <text x={205} y={694} fontFamily={MONO} fontSize={21} fill={CORAL} fontWeight={700}>M0_v (11×2): initial prototypes</text>
        <text x={205} y={728} fontFamily={SANS} fontSize={20} fill={DIM}>In the SAME 2-D feature space as Xv. Updated during training.</text>
      </g>
      <Label x={480} y={788} text="node_v and M0_v are different objects, not different spaces" size={21} color={TEAL} weight={700} />
      {/* feature-space plot */}
      <g opacity={P(t, 10.0, 11.0)}>
        <Label x={1395} y={232} text="Feature space: Xv and M0_v in ONE 2-D space" size={24} color={INK} weight={700} />
        <PlotPanel plot={plot} labels={false} />
        <VCloud plot={plot} X={data.X} opacity={0.5} />
        <VChain plot={plot} M={data.M0} r={6} />
      </g>
      <g opacity={P(t, 20.0, 21.0)}>
        <circle cx={992} cy={746} r={7} fill={TEAL} opacity={0.65} />
        <text x={1014} y={753} fontFamily={SANS} fontSize={22} fill={TEAL} fontWeight={700}>Xv: 150 observations</text>
        <line x1={1340} y1={746} x2={1384} y2={746} stroke="#8C3B26" strokeWidth={2.4} />
        <circle cx={1362} cy={746} r={6.5} fill={CORAL} stroke={INK} strokeWidth={1.2} />
        <text x={1400} y={753} fontFamily={SANS} fontSize={22} fill={CORAL} fontWeight={700}>M0_v: 11 initial prototypes</text>
        <Label x={1395} y={802} text="Both are drawn in the same axes: one shared 2-D feature space." size={21} color={DIM} />
        <Label x={1395} y={846} text="node_v is not shown here: it belongs to map space." size={21} color={TEAL} weight={700} />
      </g>
    </g>
  );
};

/* function and loops */
const Function: SceneComp = ({ t }) => {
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
  const active: number[] = t < 7 ? [0] : t < 13 ? [2] : t < 19 ? [3] : [5, 6];
  const p = clamp01((t - 18.0) / 8.0);
  const epoch = Math.min(39, Math.floor(p * 40));
  const sample = Math.min(149, Math.floor((p * 40 % 1) * 150));
  return (
    <g>
      <CodeView x={40} y={220} w={1100} lines={lines} active={active} fontSize={23} lineHeight={44} title="THE som() FUNCTION" />
      <g opacity={P(t, 0.8, 1.6)}>
        <rect x={1200} y={236} width={650} height={140} rx={14} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
        <Label x={1525} y={280} text="M = M.copy(): work on a copy" size={24} color={INK} weight={700} />
        <Label x={1525} y={328} text="the original initial weights do not change" size={22} color={DIM} />
      </g>
      <g opacity={P(t, 13.0, 13.8)}>
        <rect x={1200} y={406} width={650} height={140} rx={14} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
        <Label x={1525} y={454} text="total = epochs × len(X)" size={25} color={INK} weight={700} mono />
        <Label x={1525} y={504} text="= 40 × 150 = 6000 updates" size={27} color={CORAL} weight={700} mono />
      </g>
      <g opacity={P(t, 19.0, 19.8)}>
        <rect x={1200} y={576} width={650} height={190} rx={14} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.14} />
        <rect x={1230} y={602} width={590} height={56} rx={10} fill={CORAL} fillOpacity={0.12} stroke={CORAL} strokeOpacity={0.45} />
        <text x={1252} y={638} fontFamily={MONO} fontSize={23} fill={INK}>outer loop: epoch = {String(epoch).padStart(2, "0")} / 39</text>
        <rect x={1270} y={678} width={550} height={56} rx={10} fill={TEAL} fillOpacity={0.12} stroke={TEAL} strokeOpacity={0.45} />
        <text x={1292} y={714} fontFamily={MONO} fontSize={23} fill={INK}>inner: sample = {String(sample).padStart(3, "0")} / 149</text>
      </g>
      <Label x={960} y={826} text="one inner iteration = one online SOM update" size={24} color={DIM} />
    </g>
  );
};

/* bmu */
const Bmu: SceneComp = ({ t, data }) => {
  const step = data.steps[8] ?? data.steps[0];
  const lines = [
    { text: "x = X[rng.integers(len(X))]" },
    { text: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
  ];
  const active = t < 14 ? [0] : [1];
  const plot = makePlot({ x: 1000, y: 250, w: 820, h: 500 }, DOM);
  const x: number[] = step.x, j: number = step.j, M: number[][] = step.M_before;
  const dists = M.map((p) => (p[0] - x[0]) ** 2 + (p[1] - x[1]) ** 2);
  const maxD = Math.max(...dists);
  const xP = P(t, 0.5, 1.3), allP = P(t, 4.0, 5.0), bmuP = P(t, 10.0, 11.0), eqP = P(t, 18.0, 19.0);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <CodeView x={40} y={220} w={930} lines={lines} active={active} fontSize={22} lineHeight={48} title="INSIDE THE LOOP: SAMPLE AND BMU" />
      <g opacity={xP}>
        <rect x={40} y={430} width={930} height={360} rx={14} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.12} />
        <Label x={80} y={490} text="What each line does on this step" size={26} color={INK} weight={700} anchor="start" />
        <text x={84} y={550} fontFamily={MONO} fontSize={22} fill={INK}>x = ({x[0].toFixed(2)}, {x[1].toFixed(2)})</text>
        <Label x={430} y={550} text="one random observation" size={21} color={DIM} anchor="start" />
      </g>
      <g opacity={allP}>
        <text x={84} y={612} fontFamily={MONO} fontSize={22} fill={INK}>(M - x) ** 2  →  {M.length} squared gaps</text>
        <text x={84} y={660} fontFamily={MONO} fontSize={22} fill={INK}>.sum(axis=1)  →  {M.length} distances²</text>
      </g>
      <g opacity={bmuP}>
        <text x={84} y={722} fontFamily={MONO} fontSize={23} fill={CORAL}>argmin(...) → j = {j} (the BMU)</text>
        <Label x={530} y={776} text={`actual step t = ${step.t}`} size={22} color={DIM} />
      </g>
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} opacity={0.35} />
      <VChain plot={plot} M={M} r={6} ring={bmuP > 0 ? j : null} pulse={pulse} />
      <g opacity={xP}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={12} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 18} y={plot.Y(x[1]) - 12} text="x" size={25} color={BLUE} weight={700} anchor="start" />
      </g>
      <g opacity={allP}>
        {M.map((p, i) => (
          <line key={i} x1={plot.X(x[0])} y1={plot.Y(x[1])} x2={plot.X(p[0])} y2={plot.Y(p[1])}
            stroke={i === j ? CORAL : DIM} strokeOpacity={i === j ? 0.85 : 0.16} strokeWidth={i === j ? 3 : 1} />
        ))}
      </g>
      <g opacity={eqP}>
        <rect x={1000} y={770} width={820} height={76} rx={12} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.12} />
        <Eq name="code_bmu" x={1410} y={786} height={44} />
      </g>
    </g>
  );
};

/* schedules and mask */
const SchedulesMask: SceneComp = ({ t, data }) => {
  const step = data.steps[8] ?? data.steps[0];
  const lines = [
    { text: "eps = 1.0 - t / total" },
    { text: "r = R0 * (1.0 - t / (total - 1))" },
    { text: "neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2" },
  ];
  const active: number[] = t < 7 ? [0] : t < 15 ? [1] : [2];
  const p = clamp01((t - 1.0) / 31.0);
  const eps = 1 - p, r = 2.0 * (1 - p);
  const j: number = step.j;
  const n = data.node.length as number;
  const mx0 = 1090, mx1 = 1820, my = 650;
  const mx = (i: number) => mx0 + (i / (n - 1)) * (mx1 - mx0);
  const isN = (i: number) => Math.abs(i - j) <= r + 1e-9;
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  return (
    <g>
      <CodeView x={40} y={215} w={1020} lines={lines} active={active} fontSize={22} lineHeight={52} title="SCHEDULES AND NEIGHBOURHOOD MASK" />
      <Label x={550} y={500} text="t runs from 0 to total − 1" size={23} color={DIM} />
      <g opacity={P(t, 0.5, 1.3)}>
        <Eq name="code_sched_hard" x={550} y={536} height={72} anchor="middle" />
      </g>
      <Label x={550} y={664} text="r reaches 0 exactly on the last update" size={23} color={TEAL} />
      <Label x={550} y={712} text="every node within map distance r gets True" size={23} color={DIM} />
      <rect x={1070} y={230} width={810} height={570} rx={16} fill={PANEL} fillOpacity={0.72} stroke={INK} strokeOpacity={0.12} />
      <Label x={1475} y={278} text="Schedules and the chain mask" size={26} color={INK} weight={700} />
      <g opacity={P(t, 1.5, 2.4)}>
        <text x={1100} y={344} fontFamily={MONO} fontSize={23} fill={CORAL}>eps = {eps.toFixed(3)}</text>
        <rect x={1330} y={326} width={500} height={15} rx={7} fill="#E4DED1" />
        <rect x={1330} y={326} width={500 * eps} height={15} rx={7} fill={CORAL} />
        <text x={1100} y={402} fontFamily={MONO} fontSize={23} fill= {TEAL}>r = {r.toFixed(3)}</text>
        <rect x={1330} y={384} width={500} height={15} rx={7} fill="#E4DED1" />
        <rect x={1330} y={384} width={500 * (r / 2)} height={15} rx={7} fill= {TEAL} />
      </g>
      <Label x={1475} y={470} text="map chain: mask = (map distance to BMU ≤ r)" size={24} color={INK} weight={700} opacity={P(t, 15.0, 16.0)} />
      <g opacity={P(t, 15.0, 16.0)}>
        {Array.from({ length: n - 1 }).map((_, i) => (
          <line key={i} x1={mx(i)} y1={my} x2={mx(i + 1)} y2={my} stroke={INK} strokeOpacity={0.3} strokeWidth={1.8} />
        ))}
        {Array.from({ length: n }).map((_, i) => {
          const inside = isN(i);
          return (
            <g key={i}>
              <circle cx={mx(i)} cy={my} r={i === j ? 13 + pulse : 10}
                fill={i === j ? CORAL : inside ? "#7FA9B0" : PANEL} stroke={INK} strokeWidth={1.5} />
              {inside ? <text x={mx(i)} y={my + 34} textAnchor="middle" fontFamily={MONO} fontSize={15} fill={TEAL}>True</text> : null}
            </g>
          );
        })}
        <Label x={1475} y={740} text={`inside the mask: ${Array.from({ length: n }).filter((_, i) => isN(i)).length} nodes`} size={23} color={TEAL} weight={700} />
        <Label x={1475} y={782} text="when r < 1, only the winner itself is selected" size={22} color= {GOLD} opacity={r < 1 ? 1 : 0} />
      </g>
    </g>
  );
};

/* update */
const Update: SceneComp = ({ t, data }) => {
  const step = data.steps[9] ?? data.steps[0];
  const lines = [
    { text: "M[neighbours] += eps * (x - M[neighbours])" },
    { text: "t += 1" },
  ];
  const active = t < 15 ? [0] : [1];
  const plot = makePlot({ x: 1010, y: 250, w: 820, h: 490 }, DOM);
  const mb: number[][] = step.M_before, ma: number[][] = step.M_after;
  const j: number = step.j, nbrs: number[] = step.neighbours, x: number[] = step.x;
  const moveP = P(t, 1.0, 5.0, easeInOut);
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  const M = mb.map((p, i) => [lerp(p[0], ma[i][0], moveP), lerp(p[1], ma[i][1], moveP)]);
  return (
    <g>
      <CodeView x={40} y={220} w={940} lines={lines} active={active} fontSize={23} lineHeight={54} title="THE UPDATE LINE" />
      <Label x={510} y={470} text={`this step: winner j = ${j}, ${nbrs.length} updated nodes`} size={23} color={INK} mono />
      <Label x={510} y={518} text={`eps = ${step.eps.toFixed(3)} · r = ${step.r.toFixed(3)} · t: ${step.t} → ${step.t + 1}`} size={23} color= {CORAL} mono />
      <g opacity={P(t, 5.0, 5.8)}>
        <Eq name="code_update_hard" x={510} y={580} height={54} anchor="middle" />
      </g>
      <g opacity={P(t, 11.0, 11.8)}>
        <Chip x={510} y={720} text="only rows with neighbours == True change" color= {TEAL} fontSize={23} />
      </g>
      <g opacity={P(t, 17.0, 17.8)}>
        <Label x={510} y={800} text="nodes outside the mask keep their old weights" size={23} color={DIM} />
      </g>
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} opacity={0.35} />
      {nbrs.map((i) => {
        const p0 = mb[i], p1 = ma[i];
        if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < 0.003) return null;
        return (
          <line key={i} x1={plot.X(p0[0])} y1={plot.Y(p0[1])} x2={plot.X(p1[0])} y2={plot.Y(p1[1])}
            stroke={i === j ? CORAL : GOLD} strokeWidth={i === j ? 3.4 : 2.4} opacity={P(t, 0.8, 1.6)} />
        );
      })}
      <VChain plot={plot} M={M} r={6.5} ring={j} pulse={pulse}
        selected={nbrs.filter((i) => i !== j)}
        colorAt={(i) => (!nbrs.includes(i) ? "#CFC9BC" : "")} />
      <g opacity={P(t, 0.6, 1.2)}>
        <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={12} fill={BLUE} stroke={INK} strokeWidth={2} />
        <Label x={plot.X(x[0]) + 16} y={plot.Y(x[1]) - 12} text="x" size={23} color= {BLUE} weight={700} anchor="start" />
      </g>
    </g>
  );
};

/* snapshots and result */
const TrainResult: SceneComp = ({ t, data }) => {
  const p = P(t, 0.8, 18.0, lin);
  const snap = snapAt(data.snapshots, p);
  const plot = makePlot({ x: 950, y: 250, w: 900, h: 490 }, DOM);
  const lines = [
    { text: "    if snapshots is not None:" },
    { text: "        snapshots[epoch] = M.copy()" },
    { text: "return M" },
  ];
  const active = t < 10 ? [0, 1] : t < 16 ? [2] : [0, 1, 2];
  const mid = data.snapshots.find((s: any) => s.epoch === 20);
  return (
    <g>
      <CodeView x={40} y={220} w={840} lines={lines} active={active} fontSize={22} lineHeight={46} title="END OF EPOCH + RETURN VALUE" />
      <g opacity={P(t, 4.0, 4.8)}>
        <Label x={460} y={470} text="snapshots stores the chain after each epoch" size={24} color={INK} weight={700} />
        <Label x={460} y={520} text="the verified run: initial → epoch 20 → final" size={23} color={DIM} />
      </g>
      <g opacity={P(t, 12.0, 12.8)}>
        <rect x={70} y={580} width={230} height={220} rx={12} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <Label x={185} y={608} text="initial" size={21} color={DIM} />
        <VChain plot={makePlot({ x: 80, y: 640, w: 210, h: 140 }, DOM)} M={data.M0} r={4.2} lineOpacity={0.7} />
      </g>
      <g opacity={P(t, 14.0, 14.8)}>
        <rect x={330} y={580} width={230} height={220} rx={12} fill={PANEL} fillOpacity={0.7} stroke={INK} strokeOpacity={0.12} />
        <Label x={445} y={608} text={`after epoch ${mid?.epoch ?? 20}`} size={21} color={DIM} />
        <VChain plot={makePlot({ x: 340, y: 640, w: 210, h: 140 }, DOM)} M={mid?.M ?? data.final} r={4.2} lineOpacity={0.7} />
      </g>
      <g opacity={P(t, 16.0, 16.8)}>
        <rect x={590} y={580} width={230} height={220} rx={12} fill={PANEL} fillOpacity={0.7} stroke={CORAL} strokeOpacity={0.4} />
        <Label x={705} y={608} text="final" size={21} color={CORAL} weight={700} />
        <VChain plot={makePlot({ x: 600, y: 640, w: 210, h: 140 }, DOM)} M={data.final} r={4.2} lineOpacity={0.7} />
      </g>
      <Label x={460} y={850} text="the chain bends into the V and keeps its node order" size={22} color={TEAL} opacity={P(t, 18.0, 19.0)} />
      <Label x={1400} y={232} text="Actual snapshots from the training run" size={24} color={INK} weight={700} />
      <PlotPanel plot={plot} labels={false} />
      <VCloud plot={plot} X={data.X} opacity={0.35} />
      <VChain plot={plot} M={snap.M} r={6} />
      <Label x={1400} y={818} text={`epoch ${snap.epoch} / 40   ·   t = ${snap.t} / 6000   ·   eps = ${snap.eps.toFixed(2)}   ·   r = ${snap.r.toFixed(2)}`}
        size={22} color={DIM} mono />
    </g>
  );
};

/* wrap */
const Wrap: SceneComp = ({ t }) => {
  const rows = [
    { y: 250, title: "1 · BMU", eq: "code_bmu", code: "j = int(np.argmin(((M - x) ** 2).sum(axis=1)))" },
    { y: 420, title: "2 · Neighbourhood", formula: "‖node − node[j]‖² ≤ r²", code: "neighbours = ((node - node[j]) ** 2).sum(axis=1) <= r ** 2" },
    { y: 590, title: "3 · Update", eq: "code_update_hard", code: "M[neighbours] += eps * (x - M[neighbours])" },
  ];
  return (
    <g>
      {rows.map((row, i) => {
        const op = P(t, 0.5 + i * 2.2, 1.2 + i * 2.2);
        return (
          <g key={i} opacity={op}>
            <rect x={70} y={row.y} width={1780} height={140} rx={14} fill={PANEL} fillOpacity={0.8} stroke={INK} strokeOpacity={0.12} />
            <text x={110} y={row.y + 84} fontFamily={SANS} fontSize={28} fontWeight={700} fill={CORAL}>{row.title}</text>
            {row.eq ? <Eq name={row.eq!} x={760} y={row.y + 48} height={44} /> : (
              <text x={760} y={row.y + 84} textAnchor="middle" fontFamily={SANS} fontSize={30} fill={INK}>{row.formula}</text>
            )}
            <rect x={1120} y={row.y + 38} width={700} height={66} rx={10} fill={INK} fillOpacity={0.06} stroke={INK} strokeOpacity={0.12} />
            <text x={1140} y={row.y + 82} fontFamily={MONO} fontSize={17} fill={INK} xmlSpace="preserve">{row.code}</text>
          </g>
        );
      })}
      <Label x={960} y={820} text="winner = argmin · neighbourhood = map-distance mask · update = weighted move toward x" size={24} color= {TEAL} weight={700} opacity={P(t, 7.5, 8.3)} />
    </g>
  );
};

export const SCENES: Record<string, SceneComp> = {
  title: Title, setup: Setup, initial: Initial, function: Function, bmu: Bmu,
  schedules_mask: SchedulesMask, update: Update, train_result: TrainResult, wrap: Wrap,
};
