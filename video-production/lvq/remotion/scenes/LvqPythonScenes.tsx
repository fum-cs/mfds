import React from "react";
import { P, clamp01, lerp, makePlot, PlotPanel, CodeView, Label } from "../lib";
import { W, H, INK, DIM, TEAL, CORAL, GOLD, BLUE, PAPER, PANEL, SANS, MONO, CONTENT_TOP, CONTENT_BOTTOM } from "../theme";

type SceneProps = { t: number; data: any; scene: any; index: number };

const TitleScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.6);
  return (
    <g>
      <text x={W / 2} y={H / 2 - 40} textAnchor="middle" fontFamily={SANS} fontSize={56} fontWeight={700} fill={INK} opacity={op}>
        LVQ Python Implementation
      </text>
      <text x={W / 2} y={H / 2 + 20} textAnchor="middle" fontFamily={SANS} fontSize={30} fill={TEAL} opacity={op}>
        Code walkthrough and visualization
      </text>
    </g>
  );
};

const SetupScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  const lines = [
    { text: "def make_mixture(n_per_class=100, n_means=10, seed=0):" },
    { text: "    rng = np.random.default_rng(seed)" },
    { text: "    centres = np.array([[1.5,0],[0,1.5],[1.5,1.5]])" },
    { text: "    for k in range(3):" },
    { text: "        means = centres[k] + rng.normal(0.5, (10,2))" },
    { text: "        pick = rng.integers(0, 10, n_per_class)" },
    { text: "        noise = rng.normal(0, sqrt(1/5), (n_per_class, 2))" },
    { text: "        X.append(means[pick] + noise)" },
    { text: "        y.append(np.full(n_per_class, k))" },
    { text: "    return np.vstack(X), np.concatenate(y)" },
    { text: "" },
    { text: "X_train, y_train = make_mixture(seed=0)" },
    { text: "X_train, X_test = standardize(X_train, X_test)" },
  ];
  return (
    <g opacity={op}>
      <CodeView x={120} y={240} w={800} lines={lines} fontSize={20} lineHeight={34} />
      <Label x={1050} y={300} text="3 classes, 2 features" size={20} color={DIM} anchor="middle" />
      <Label x={1050} y={330} text="100 points per class" size={18} color={DIM} anchor="middle" />
      <Label x={1050} y={360} text="Standardize with training" size={18} color={TEAL} anchor="middle" />
      <Label x={1050} y={390} text="statistics only." size={18} color={TEAL} anchor="middle" />
    </g>
  );
};

const NcmCodeScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  const lines = [
    { text: "def nearest_class_mean_prototypes(X, y):" },
    { text: "    classes = np.unique(y)" },
    { text: "    means = np.vstack([" },
    { text: "        X[y == k].mean(axis=0) for k in classes" },
    { text: "    ])" },
    { text: "    return means, classes" },
    { text: "" },
    { text: "# Result: 3 prototypes (one per class)" },
  ];
  return (
    <g opacity={op}>
      <CodeView x={120} y={240} w={700} lines={lines} fontSize={22} lineHeight={36} />
      <Label x={950} y={300} text="Simplest baseline" size={20} color={DIM} anchor="middle" />
      <Label x={950} y={340} text="One representative per class" size={18} color={TEAL} anchor="middle" />
      <Label x={950} y={370} text="at the arithmetic mean." size={18} color={TEAL} anchor="middle" />
      <Label x={950} y={420} text="Too crude for multimodal" size={18} color={CORAL} anchor="middle" />
      <Label x={950} y={450} text="or irregular classes." size={18} color={CORAL} anchor="middle" />
    </g>
  );
};

const KmeansCodeScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  const lines = [
    { text: "def kmeans_prototypes(X, y, R=5, seed=0):" },
    { text: "    protos, pclass = [], []" },
    { text: "    for k in np.unique(y):" },
    { text: "        km = KMeans(n_clusters=R," },
    { text: "                    n_init=10," },
    { text: "                    random_state=seed).fit(X[y==k])" },
    { text: "        protos.append(km.cluster_centers_)" },
    { text: "        pclass.append(np.full(R, k))" },
    { text: "    return np.vstack(protos), np.concatenate(pclass)" },
    { text: "" },
    { text: "# Result: 15 prototypes (5 per class)" },
  ];
  return (
    <g opacity={op}>
      <CodeView x={120} y={240} w={750} lines={lines} fontSize={20} lineHeight={34} />
      <Label x={980} y={300} text="Cluster each class" size={20} color={DIM} anchor="middle" />
      <Label x={980} y={330} text="independently." size={18} color={DIM} anchor="middle" />
      <Label x={980} y={370} text="Labels split the data;" size={18} color={TEAL} anchor="middle" />
      <Label x={980} y={400} text="K-means is unsupervised." size={18} color={TEAL} anchor="middle" />
      <Label x={980} y={450} text="Other classes have no say" size={18} color={CORAL} anchor="middle" />
      <Label x={980} y={480} text="in placement." size={18} color={CORAL} anchor="middle" />
    </g>
  );
};

const LvqCodeScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  const lines = [
    { text: "def lvq1(X, y, protos, pclass, epochs=150, eps0=0.1, seed=0):" },
    { text: "    m, c = protos.copy(), pclass.copy()" },
    { text: "    rng = np.random.default_rng(seed)" },
    { text: "    for epoch in range(epochs):" },
    { text: "        eps = eps0 / (1.0 + epoch)" },
    { text: "        for i in rng.permutation(len(X)):" },
    { text: "            x = X[i]" },
    { text: "            j = ((m - x)**2).sum(1).argmin()" },
    { text: "            if c[j] == y[i]:" },
    { text: "                m[j] += eps * (x - m[j])  # attract" },
    { text: "            else:" },
    { text: "                m[j] -= eps * (x - m[j])  # repel" },
    { text: "    return m, c" },
  ];
  return (
    <g opacity={op}>
      <CodeView x={120} y={240} w={780} lines={lines} fontSize={20} lineHeight={34} />
      <Label x={1000} y={290} text="One prototype per observation" size={18} color={DIM} anchor="middle" />
      <Label x={1000} y={320} text="Fresh random permutation" size={18} color={DIM} anchor="middle" />
      <Label x={1000} y={350} text="each epoch." size={18} color={DIM} anchor="middle" />
      <Label x={1000} y={400} text="ε decays: ε₀/(1+epoch)" size={18} color={GOLD} anchor="middle" />
      <Label x={1000} y={450} text="Attract when labels agree" size={18} color={TEAL} anchor="middle" />
      <Label x={1000} y={480} text="Repel when they disagree" size={18} color={CORAL} anchor="middle" />
    </g>
  );
};

const PredictCodeScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  const lines = [
    { text: "def predict(X, protos, pclass):" },
    { text: "    d = ((X[:, None, :] - protos[None, :, :])**2).sum(2)" },
    { text: "    return pclass[d.argmin(axis=1)]" },
    { text: "" },
    { text: "# Nearest-prototype classifier" },
    { text: "# label of closest prototype" },
  ];
  return (
    <g opacity={op}>
      <CodeView x={120} y={260} w={650} lines={lines} fontSize={22} lineHeight={36} />
      <Label x={900} y={320} text="Squared Euclidean distance" size={20} color={DIM} anchor="middle" />
      <Label x={900} y={350} text="to all prototypes." size={18} color={DIM} anchor="middle" />
      <Label x={900} y={400} text="argmin → index of winner" size={18} color={TEAL} anchor="middle" />
      <Label x={900} y={430} text="pclass[index] → class label" size={18} color={TEAL} anchor="middle" />
    </g>
  );
};

const TrainingRunScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  const plot = makePlot({ x: 160, y: 230, w: 700, h: 600 }, { xmin: -3, xmax: 3, ymin: -3, ymax: 3 });
  const colors = ["#2B6CB0", "#C0492F", "#B87A0A"];
  const snaps = data.snapshots || [];
  const idx = Math.min(snaps.length - 1, Math.floor(clamp01(t / 8) * (snaps.length - 1)));
  const snap = snaps[idx] || { M: data.km_protos, epoch: 0, eps: 0.1 };
  const M = snap.M || data.km_protos;
  const pclass = data.km_class;
  return (
    <g opacity={op}>
      <PlotPanel plot={plot} axisNames={["x₁", "x₂"]} />
      {data.X_train.map((pt: number[], i: number) => (
        <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={2} fill={colors[data.y_train[i]]} opacity={0.25} />
      ))}
      {M.map((p: number[], i: number) => (
        <circle key={i} cx={plot.X(p[0])} cy={plot.Y(p[1])} r={6} fill={colors[pclass[i]]} stroke={INK} strokeWidth={1.5} />
      ))}
      <Label x={980} y={280} text={`Epoch: ${snap.epoch ?? 0}`} size={20} color={DIM} anchor="middle" />
      <Label x={980} y={310} text={`ε = ${(snap.eps ?? 0.1).toFixed(4)}`} size={18} color={DIM} anchor="middle" mono />
      <Label x={980} y={360} text="Starting from K-means" size={18} color={TEAL} anchor="middle" />
      <Label x={980} y={390} text="positions." size={18} color={TEAL} anchor="middle" />
      <Label x={980} y={440} text="LVQ adapts prototypes" size={18} color={CORAL} anchor="middle" />
      <Label x={980} y={470} text="using class labels." size={18} color={CORAL} anchor="middle" />
    </g>
  );
};

const ResultsScene: React.FC<SceneProps> = ({ t, data }) => {
  const op = clamp01(t / 0.5);
  return (
    <g opacity={op}>
      <Label x={W / 2} y={260} text="Method              Train error    Test error" size={22} color={DIM} mono />
      <Label x={W / 2} y={300} text={`NCM (1/proto)       ${data.ncm_train_err}          ${data.ncm_test_err}`} size={22} color={TEAL} mono />
      <Label x={W / 2} y={340} text={`K-means (5/proto)   ${data.km_train_err}          ${data.km_test_err}`} size={22} color={GOLD} mono />
      <Label x={W / 2} y={380} text={`LVQ1 (5/proto)      ${data.lvq_train_err}          ${data.lvq_test_err}`} size={22} color={CORAL} mono weight={700} />
      <Label x={W / 2} y={440} text="Median gap to enemy prototype:" size={20} color={DIM} />
      <Label x={W / 2} y={470} text={`Before: ${data.gap_before}    After: ${data.gap_after}`} size={20} color={TEAL} mono />
      <Label x={W / 2} y={540} text="LVQ moves prototypes away from boundaries." size={20} color={INK} weight={600} />
      <Label x={W / 2} y={570} text="Test error confirms generalization." size={18} color={DIM} />
    </g>
  );
};

const SummaryScene: React.FC<SceneProps> = ({ t }) => {
  const op = clamp01(t / 0.5);
  return (
    <g opacity={op}>
      <Label x={120} y={260} text="• Data: 3-class mixture, 2 features, 100 pts/class" size={20} color={INK} anchor="start" />
      <Label x={120} y={300} text="• NCM: 1 prototype per class (class mean)" size={20} color={INK} anchor="start" />
      <Label x={120} y={340} text="• K-means: 5 prototypes per class (unsupervised)" size={20} color={INK} anchor="start" />
      <Label x={120} y={380} text="• LVQ1: attract/repel online updates" size={20} color={TEAL} anchor="start" />
      <Label x={120} y={420} text="• ε decays: ε₀/(1+epoch)" size={20} color={GOLD} anchor="start" />
      <Label x={120} y={460} text="• Prototypes move away from boundaries" size={20} color={CORAL} anchor="start" />
      <Label x={W / 2} y={540} text="Next: training evolution and decision regions" size={20} color={TEAL} weight={600} />
    </g>
  );
};

export const SCENES: Record<string, React.FC<SceneProps>> = {
  title: TitleScene,
  setup: SetupScene,
  "ncm-code": NcmCodeScene,
  "kmeans-code": KmeansCodeScene,
  "lvq-code": LvqCodeScene,
  "predict-code": PredictCodeScene,
  "training-run": TrainingRunScene,
  results: ResultsScene,
  summary: SummaryScene,
};
