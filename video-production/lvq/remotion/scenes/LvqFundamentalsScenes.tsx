import React from "react";
import { P, clamp01, lerp, easeOut, smooth, makePlot, PlotPanel, CodeView, Label, Chip } from "../lib";
import { W, H, INK, DIM, TEAL, CORAL, GOLD, BLUE, PAPER, PANEL, SANS, MONO, CONTENT_TOP, CONTENT_BOTTOM } from "../theme";

const DATA = (window as any).__LVQ_DATA__;

type SceneProps = { t: number; data: any; scene: any; index: number };

/* helper to get data */
const D = (data: any) => data;

/* ---- shared plot setup ---- */
const makeMainPlot = () => makePlot(
  { x: 160, y: 230, w: 700, h: 600 },
  { xmin: -3, xmax: 3, ymin: -3, ymax: 3 }
);

/* ---- Scene 1: Title ---- */
export const TitleScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.6);
  return (
    <g>
      <text x={W / 2} y={H / 2 - 40} textAnchor="middle" fontFamily={SANS} fontSize={56} fontWeight={700} fill={INK} opacity={op}>
        Learning Vector Quantization
      </text>
      <text x={W / 2} y={H / 2 + 20} textAnchor="middle" fontFamily={SANS} fontSize={30} fill={TEAL} opacity={op}>
        Supervised prototype-based classification
      </text>
      <text x={W / 2} y={H / 2 + 80} textAnchor="middle" fontFamily={SANS} fontSize={22} fill={DIM} opacity={op}>
        LVQ1: attract when classes agree, repel when they disagree
      </text>
    </g>
  );
};

/* ---- Scene 2: Motivation ---- */
export const MotivationScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const X = data.X_train;
  const y = data.y_train;
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {X.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={5.5}
          fill={colors[y[i]]} opacity={0.55} />
      ))}
      <Label x={W / 2 + 200} y={260} text="Three overlapping classes" size={24} color={INK} weight={700} anchor="middle" />
      <Label x={W / 2 + 200} y={300} text="Each class has 10 cluster centres" size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 200} y={330} text="with Gaussian noise added." size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 200} y={380} text="Goal: place labelled prototypes" size={20} color={TEAL} weight={600} anchor="middle" />
      <Label x={W / 2 + 200} y={410} text="so a new point is classified" size={20} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 200} y={440} text="by its nearest prototype." size={20} color={TEAL} anchor="middle" />
    </g>
  );
};

/* ---- Scene 3: NPC rule ---- */
export const NpcRuleScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const protos = data.ncm_protos;
  const pclass = data.ncm_class;
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  const Eq = (props: any) => null;
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {protos.map((p: number[], i: number) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={10}
          fill={colors[pclass[i]]} stroke={INK} strokeWidth={2} />
      ))}
      <Label x={W / 2 + 250} y={300} text="Given K*R labelled prototypes" size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={330} text="m_1, ..., m_{KR}" size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={360} text="each with class label c_j" size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={410} text="Classify x by:" size={20} color={TEAL} weight={600} anchor="middle" />
      <Label x={W / 2 + 250} y={440} text="label of closest prototype" size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={470} text="j* = argmin ||x - m_j||" size={18} color={TEAL} anchor="middle" mono />
    </g>
  );
};

/* ---- Scene 4: NCM ---- */
export const NcmScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const protos = data.ncm_protos;
  const pclass = data.ncm_class;
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {protos.map((p: number[], i: number) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={12}
          fill={colors[pclass[i]]} stroke={INK} strokeWidth={2.5} />
      ))}
      <Label x={W / 2 + 250} y={280} text="One prototype per class" size={20} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={310} text="placed at the class mean." size={20} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={360} text="Simple and interpretable" size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={390} text="but too crude for multimodal" size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={420} text="or irregularly shaped classes." size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={470} text={`Training error: ${data.ncm_train_err}`} size={18} color={CORAL} anchor="middle" weight={600} />
      <Label x={W / 2 + 250} y={500} text={`Test error: ${data.ncm_test_err}`} size={18} color={CORAL} anchor="middle" weight={600} />
    </g>
  );
};

/* ---- Scene 5: Voronoi ---- */
export const VoronoiScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const protos = data.ncm_protos;
  const pclass = data.ncm_class;
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {protos.map((p: number[], i: number) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={12}
          fill={colors[pclass[i]]} stroke={INK} strokeWidth={2.5} />
      ))}
      <Label x={W / 2 + 250} y={280} text="Each prototype owns a cell:" size={20} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={310} text="points closer to it than" size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={340} text="to any other prototype." size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={390} text="A class region is the union" size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={420} text="of all cells with that label." size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={470} text="Boundary is piecewise linear." size={18} color={CORAL} anchor="middle" weight={600} />
    </g>
  );
};

/* ---- Scene 6: LVQ rules ---- */
export const LvqRulesScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  return (
    <g opacity={op}>
      <Label x={W / 2} y={260} text="Given training point x_i with label g_i" size={22} color={DIM} />
      <Label x={W / 2} y={300} text="and nearest prototype m_j with label c_j:" size={22} color={DIM} />
      <Label x={300} y={380} text="If g_i = c_j (same class):" size={24} color={TEAL} weight={600} anchor="start" />
      <Label x={300} y={420} text="m_j  ←  m_j + ε (x_i − m_j)" size={24} color={TEAL} anchor="start" mono />
      <Label x={300} y={450} text="Move prototype TOWARD the point" size={18} color={TEAL} anchor="start" />
      <Label x={300} y={520} text="If g_i ≠ c_j (different class):" size={24} color={CORAL} weight={600} anchor="start" />
      <Label x={300} y={560} text="m_j  ←  m_j − ε (x_i − m_j)" size={24} color={CORAL} anchor="start" mono />
      <Label x={300} y={590} text="Move prototype AWAY from the point" size={18} color={CORAL} anchor="start" />
      <Label x={W / 2} y={660} text="Learning rate ε decreases to zero over epochs." size={20} color={GOLD} weight={600} />
      <Label x={W / 2} y={690} text="ε_epoch = ε_0 / (1 + epoch)" size={20} color={GOLD} anchor="middle" mono />
    </g>
  );
};

/* ---- Scene 7: Single step ---- */
export const SingleStepScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const step = data.single_step || {};
  const M_before = step.M_before || data.km_protos;
  const M_after = step.M_after || data.km_protos;
  const x = step.x || [0, 0];
  const j = step.j ?? 0;
  const k = clamp01((t - 1) / 3);
  const M = M_before.map((p: number[], i: number) =>
    p.map((v: number, ci: number) => lerp(v, M_after[i][ci], k))
  );
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  const pclass = data.km_class;
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {/* data points (faint) */}
      {data.X_train.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4.5}
          fill={colors[data.y_train[i]]} opacity={0.25} />
      ))}
      {/* prototypes before (ghost) */}
      {M_before.map((p: number[], i: number) => (
        <circle key={`b${i}`} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={6}
          fill={colors[pclass[i]]} opacity={0.25} stroke={INK} strokeWidth={1} />
      ))}
      {/* prototypes after (solid) */}
      {M.map((p: number[], i: number) => (
        <circle key={`a${i}`} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={i === j ? 9 : 6}
          fill={colors[pclass[i]]} opacity={i === j ? 1 : 0.7}
          stroke={i === j ? CORAL : INK} strokeWidth={i === j ? 2.5 : 1.5} />
      ))}
      {/* training point x */}
      <circle cx={plot.X(x[0])} cy={plot.Y(x[1])} r={8} fill={GOLD} stroke={INK} strokeWidth={2} />
      <Label x={plot.X(x[0]) + 15} y={plot.Y(x[1]) - 15} text="x" size={16} color={GOLD} weight={700} anchor="start" />
      <Label x={W / 2 + 250} y={300} text={`Winner: prototype ${j}`} size={18} color={CORAL} anchor="middle" weight={600} />
      <Label x={W / 2 + 250} y={340} text={`Point label: ${step.label ?? "?"}`} size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={370} text={`Proto label: ${step.proto_class ?? "?"}`} size={18} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={420} text={step.label === step.proto_class ? "Same class → ATTRACT" : "Different → REPEL"} size={20} color={step.label === step.proto_class ? TEAL : CORAL} anchor="middle" weight={700} />
    </g>
  );
};

/* ---- Scene 8: Training ---- */
export const TrainingScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makeMainPlot();
  const snaps = data.snapshots || [];
  const idx = Math.min(snaps.length - 1, Math.floor(clamp01(t / 6) * (snaps.length - 1)));
  const snap = snaps[idx] || { M: data.km_protos };
  const M = snap.M || data.km_protos;
  const pclass = data.km_class;
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {data.X_train.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={4.5}
          fill={colors[data.y_train[i]]} opacity={0.3} />
      ))}
      {M.map((p: number[], i: number) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={7}
          fill={colors[pclass[i]]} stroke={INK} strokeWidth={1.5} />
      ))}
      <Label x={W / 2 + 250} y={280} text={`Epoch: ${snap.epoch ?? 0}`} size={20} color={DIM} anchor="middle" />
      <Label x={W / 2 + 250} y={310} text={`ε = ${snap.eps?.toFixed(3) ?? "?"}`} size={18} color={DIM} anchor="middle" mono />
      <Label x={W / 2 + 250} y={360} text="Prototypes start from" size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={390} text="K-means positions." size={18} color={TEAL} anchor="middle" />
      <Label x={W / 2 + 250} y={440} text="LVQ moves them away" size={18} color={CORAL} anchor="middle" weight={600} />
      <Label x={W / 2 + 250} y={470} text="from decision boundaries" size={18} color={CORAL} anchor="middle" />
      <Label x={W / 2 + 250} y={500} text="and competing prototypes." size={18} color={CORAL} anchor="middle" />
    </g>
  );
};

/* ---- Scene 9: Comparison ---- */
export const ComparisonScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  return (
    <g opacity={op}>
      <Label x={W / 2} y={260} text="Method              Train error    Test error" size={22} color={DIM} mono />
      <Label x={W / 2} y={300} text={`NCM (1/proto)       ${data.ncm_train_err}          ${data.ncm_test_err}`} size={22} color={TEAL} mono />
      <Label x={W / 2} y={340} text={`K-means (5/proto)   ${data.km_train_err}          ${data.km_test_err}`} size={22} color={GOLD} mono />
      <Label x={W / 2} y={380} text={`LVQ1 (5/proto)      ${data.lvq_train_err}          ${data.lvq_test_err}`} size={22} color={CORAL} mono weight={700} />
      <Label x={W / 2} y={440} text="Median gap to enemy prototype:" size={20} color={DIM} />
      <Label x={W / 2} y={470} text={`Before LVQ: ${data.gap_before}    After LVQ: ${data.gap_after}`} size={20} color={TEAL} mono />
      <Label x={W / 2} y={540} text="LVQ moves prototypes away from boundaries." size={20} color={INK} weight={600} />
      <Label x={W / 2} y={570} text="But test error must confirm generalization." size={18} color={DIM} />
    </g>
  );
};

/* ---- Scene 10: Summary ---- */
export const SummaryScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  return (
    <g opacity={op}>
      <Label x={120} y={260} text="• LVQ is a supervised classification method." size={20} color={INK} anchor="start" />
      <Label x={120} y={300} text="• Each prototype carries a class label." size={20} color={INK} anchor="start" />
      <Label x={120} y={340} text="• Classify by nearest prototype (Voronoi cells)." size={20} color={INK} anchor="start" />
      <Label x={120} y={380} text="• Attract: move toward point when classes agree." size={20} color={TEAL} anchor="start" />
      <Label x={120} y={420} text="• Repel: move away when classes disagree." size={20} color={CORAL} anchor="start" />
      <Label x={120} y={460} text="• Learning rate ε decays to zero." size={20} color={GOLD} anchor="start" />
      <Label x={120} y={500} text="• LVQ1 has no fixed objective function." size={20} color={DIM} anchor="start" />
      <Label x={120} y={540} text="• K-means is useful init, not required." size={20} color={DIM} anchor="start" />
      <Label x={W / 2} y={620} text="Next: Python implementation and 2D training visualization" size={20} color={TEAL} weight={600} />
    </g>
  );
};

export const SCENES: Record<string, React.FC<SceneProps>> = {
  title: TitleScene,
  motivation: MotivationScene,
  "npc-rule": NpcRuleScene,
  ncm: NcmScene,
  voronoi: VoronoiScene,
  "lvq-rules": LvqRulesScene,
  "single-step": SingleStepScene,
  training: TrainingScene,
  comparison: ComparisonScene,
  summary: SummaryScene,
};
