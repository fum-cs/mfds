import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM, PAPER, INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import { clamp01, smooth, makePlot, PlotPanel, lerp } from "../lib";
import bridgeRaw from "../data/bridge_stages.json";
import sixRaw from "../data/sixobs_stages.json";

const BD = bridgeRaw as any;
const SD = sixRaw as any;

const DIAGRAMS: Record<string, string> = {
  motivation: "diagrams/motivation.png",
  paradigms: "diagrams/paradigms.png",
  dendrogram: "diagrams/dendrogram.png",
  linkage: "diagrams/linkage.png",
  linkage_pairs: "diagrams/linkage.png",
  sixobs_linkage: "diagrams/sixobs_linkage.png",
  divisive: "diagrams/divisive.png",
  divisive_example: "diagrams/divisive.png",
  advantages: "diagrams/advantages.png",
  summary: "diagrams/summary.png",
};

export const SCENES: Record<string, React.FC<any>> = {};

const makeScene = (id: string) => {
  const Comp: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ t }) => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();
    const local = frame / fps;
    const op = smooth(clamp01(local / 0.6));
    const img = DIAGRAMS[id];
    return (
      <g opacity={op}>
        {img ? (
          <foreignObject x={80} y={CONTENT_TOP} width={W - 160} height={CONTENT_BOTTOM - CONTENT_TOP}>
            <div style={{ width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center" }}>
              <img src={staticFile(img)} style={{ maxWidth: "100%", maxHeight: "100%", objectFit: "contain" }} />
            </div>
          </foreignObject>
        ) : null}
      </g>
    );
  };
  return Comp;
};

Object.keys(DIAGRAMS).forEach((id) => { SCENES[id] = makeScene(id); });

/* ---------------- helpers ---------------- */

const GROUP_COLORS = ["#2F5F6B", "#C0492F", "#2ca02c", "#777777", "#B87A0A", "#2B6CB0", "#7b2cbf"];
const bridgeColorForRep = (rep: number) => {
  if (rep < 8) return TEAL;
  if (rep < 16) return CORAL;
  if (rep < 24) return "#2ca02c";
  return "#777777";
};

function stageIndex(local: number, duration: number, nStages: number, intro = 0.5) {
  const t0 = Math.max(0, local - intro);
  const segDur = Math.max(0.1, (duration - intro - 0.4) / nStages);
  let idx = Math.floor(t0 / segDur);
  if (idx < 0) idx = 0;
  if (idx > nStages - 1) idx = nStages - 1;
  return { idx };
}

/* ---------------- Title card scene ---------------- */

const TitleCardScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const op = smooth(clamp01(local / 0.6));
  const title = scene.slide[0] || "";
  const sub = scene.slide[1] || "";
  return (
    <g opacity={op}>
      <rect x={W / 2 - 420} y={CONTENT_TOP + 120} width={840} height={300} rx={24} fill={PANEL} fillOpacity={0.9} stroke={TEAL} strokeOpacity={0.3} strokeWidth={2} />
      <text x={W / 2} y={CONTENT_TOP + 250} textAnchor="middle" fontFamily={SANS} fontSize={52} fontWeight={700} fill={INK}>{title}</text>
      <text x={W / 2} y={CONTENT_TOP + 310} textAnchor="middle" fontFamily={SANS} fontSize={28} fill={TEAL}>{sub}</text>
      <line x1={W / 2 - 160} y1={CONTENT_TOP + 340} x2={W / 2 + 160} y2={CONTENT_TOP + 340} stroke={CORAL} strokeWidth={3} />
    </g>
  );
};

SCENES["title"] = () => null;
SCENES["section_agglomerative"] = TitleCardScene;
SCENES["section_divisive"] = TitleCardScene;
SCENES["sixobs_title_complete"] = TitleCardScene;

/* ---------------- Bridge scene ---------------- */

const BridgeScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const stages = BD.stages as number[];
  const nStages = stages.length;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  const panelW = 820;
  const panelH = 680;
  const gap = 60;
  const totalW = panelW * 2 + gap;
  const startX = (W - totalW) / 2;
  const topY = CONTENT_TOP + 10;

  const methods = ["single", "complete"];
  const titles = ["Single linkage", "Complete linkage"];

  return (
    <g>
      {methods.map((method, mi) => {
        const px = startX + mi * (panelW + gap);
        const py = topY;
        const plot = makePlot({ x: px + 30, y: py + 50, w: panelW - 60, h: panelH - 110 }, { xmin: -5, xmax: 5, ymin: -1.2, ymax: 6.2 });
        const labels = BD.methods[method].labels[stageIdx] as number[];
        const repMap: Record<number, number> = {};
        labels.forEach((lab, pi) => {
          if (repMap[lab] === undefined || pi < repMap[lab]) repMap[lab] = pi;
        });
        const clusters: Record<number, number[]> = {};
        labels.forEach((lab, pi) => {
          if (!clusters[lab]) clusters[lab] = [];
          clusters[lab].push(pi);
        });
        const mergesDone = stages[stageIdx];
        const remaining = BD.points.length - mergesDone;
        return (
          <g key={method}>
            <text x={px + panelW / 2} y={py + 34} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={700} fill={INK}>{titles[mi]}</text>
            <PlotPanel plot={plot} labels={true} axisNames={["x", "y"]} />
            {/* points colored by current cluster membership */}
            {BD.points.map((pt: number[], i: number) => {
              const lab = labels[i];
              const rep = repMap[lab];
              const color = bridgeColorForRep(rep);
              return (
                <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={7} fill={color} stroke={INK} strokeWidth={1.4} opacity={0.95} />
              );
            })}
            <text x={px + panelW / 2} y={py + panelH + 4} textAnchor="middle" fontFamily={MONO} fontSize={20} fill={DIM}>
              {mergesDone} merges · {remaining} clusters
            </text>
          </g>
        );
      })}
      {/* legend */}
      <g>
        <rect x={W / 2 - 230} y={CONTENT_BOTTOM - 46} width={460} height={40} rx={10} fill={PANEL} fillOpacity={0.9} stroke={INK} strokeOpacity={0.12} strokeWidth={1.2} />
        <text x={W / 2} y={CONTENT_BOTTOM - 20} textAnchor="middle" fontFamily={SANS} fontSize={20} fontWeight={700} fill={INK}>
          Same color = same current cluster
        </text>
      </g>
      <text x={W / 2} y={CONTENT_BOTTOM - 70} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        Both panels use the same data and merge count; only the linkage rule differs.
      </text>
      {/* annotations */}
      <text x={startX + panelW / 2} y={topY - 4} textAnchor="middle" fontFamily={SANS} fontSize={17} fill={TEAL}>
        minimum cross-cluster distance
      </text>
      <text x={startX + panelW + gap + panelW / 2} y={topY - 4} textAnchor="middle" fontFamily={SANS} fontSize={17} fill={CORAL}>
        maximum cross-cluster distance
      </text>
    </g>
  );
};

SCENES["bridge"] = BridgeScene;

/* ---------------- Six observations: single linkage ---------------- */

function makeSixObsScene(method: string, title: string) {
  const Comp: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
    const frame = useCurrentFrame();
    const { fps } = useVideoConfig();
    const local = frame / fps;
    const duration = scene.end - scene.start;
    const nStages = 6;
    const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

    const points = SD.points as number[];
    const names = SD.names as string[];
    const labels = SD.methods[method].labels[stageIdx] as number[];
    const heights = SD.methods[method].heights as number[];
    const merges = SD.methods[method].merges as number[][];
    const repMap: Record<number, number> = {};
    labels.forEach((lab, pi) => {
      if (repMap[lab] === undefined || pi < repMap[lab]) repMap[lab] = pi;
    });
    const clusters: Record<number, number[]> = {};
    labels.forEach((lab, pi) => {
      if (!clusters[lab]) clusters[lab] = [];
      clusters[lab].push(pi);
    });
    const mergeIdx = stageIdx - 1;
    const height = mergeIdx >= 0 ? heights[stageIdx] : 0;
    const mergeInfo = mergeIdx >= 0 && mergeIdx < merges.length ? merges[mergeIdx] : null;

    const xPix = (c: number) => 260 + ((c + 1) / 17) * (W - 520);
    const lineY = 500;

    const SixColors = [TEAL, CORAL, GOLD, BLUE, "#2ca02c", "#777777"];

    return (
      <g>
        <text x={W / 2} y={CONTENT_TOP + 10} textAnchor="middle" fontFamily={SANS} fontSize={34} fontWeight={700} fill={INK}>{title}</text>
        <line x1={260} y1={lineY} x2={W - 260} y2={lineY} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
        {Array.from({ length: 17 }).map((_, i) => {
          const v = i - 1;
          if (v < 0 || v > 16) return null;
          const x = xPix(v);
          return <line key={i} x1={x} y1={lineY - 8} x2={x} y2={lineY + 8} stroke={DIM} strokeOpacity={0.5} strokeWidth={1} />;
        })}
        {[0, 3, 8, 15].map((v) => (
          <text key={v} x={xPix(v)} y={lineY + 34} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={DIM}>{v}</text>
        ))}
        {/* cluster spans */}
        {Object.keys(clusters).map((ck) => {
          const ci = Number(ck);
          const idxs = clusters[ci];
          const xs = idxs.map((i) => points[i]);
          const minC = Math.min(...xs);
          const maxC = Math.max(...xs);
          const x1 = xPix(minC) - 16;
          const x2 = xPix(maxC) + 16;
          const rep = repMap[ci];
          const color = SixColors[rep % SixColors.length];
          const isNew = mergeIdx >= 0 && mergeInfo && idxs.length >= 2;
          return (
            <rect key={ci} x={x1} y={lineY - 44} width={x2 - x1} height={88} rx={18}
              fill={color} fillOpacity={isNew ? 0.24 : 0.12} stroke={color} strokeOpacity={isNew ? 0.9 : 0.5} strokeWidth={isNew ? 3 : 1.6} />
          );
        })}
        {/* points */}
        {points.map((c, i) => {
          const lab = labels[i];
          const rep = repMap[lab];
          const color = SixColors[rep % SixColors.length];
          return (
            <g key={i}>
              <circle cx={xPix(c)} cy={lineY} r={12} fill={color} stroke={INK} strokeWidth={1.8} />
              <text x={xPix(c)} y={lineY - 62} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={INK}>{names[i]}</text>
              <text x={xPix(c)} y={lineY + 62} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={DIM}>{c}</text>
            </g>
          );
        })}
        {/* merge height */}
        <text x={W - 120} y={CONTENT_TOP + 60} textAnchor="end" fontFamily={MONO} fontSize={24} fill={CORAL} fontWeight={700}>
          {stageIdx === 0 ? "initial: 6 clusters" : `merge ${stageIdx}: height = ${height}`}
        </text>
        {stageIdx > 0 && mergeInfo ? (
          <text x={W - 120} y={CONTENT_TOP + 92} textAnchor="end" fontFamily={SANS} fontSize={18} fill={DIM}>
            merged clusters {mergeInfo[0]}, {mergeInfo[1]} → size {mergeInfo[2]}
          </text>
        ) : null}
        <text x={W / 2} y={CONTENT_BOTTOM - 10} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
          Same color = same current cluster
        </text>
      </g>
    );
  };
  return Comp;
}

SCENES["sixobs"] = makeSixObsScene("single", "Single linkage");
SCENES["sixobs_complete"] = makeSixObsScene("complete", "Complete linkage");

/* ---------------- Z matrices scene (single linkage) ---------------- */

const Z_ROWS = [
  { row: [0, 1, 1, 2], text: "Merge A and B at distance 1. New cluster 6 contains A, B." },
  { row: [3, 4, 1, 2], text: "Merge D and E at distance 1. New cluster 7 contains D, E." },
  { row: [2, 6, 2, 3], text: "Merge C (index 2) with cluster 6 at distance 2. New cluster 8 contains A, B, C." },
  { row: [7, 8, 5, 5], text: "Merge cluster 7 (D,E) with cluster 8 (A,B,C) at distance 5. New cluster 9 contains five observations." },
  { row: [5, 9, 6, 6], text: "Merge F (index 5) with cluster 9 at distance 6. Final cluster contains all six observations." },
];

const ZMatricesScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 5;
  const { idx: stepIdx } = stageIndex(local, duration, nStages, 0.5);

  const points = SD.points as number[];
  const names = SD.names as string[];
  const labels = SD.methods.single.labels[stepIdx + 1] as number[];
  const repMap: Record<number, number> = {};
  labels.forEach((lab, pi) => {
    if (repMap[lab] === undefined || pi < repMap[lab]) repMap[lab] = pi;
  });

  const SixColors = [TEAL, CORAL, GOLD, BLUE, "#2ca02c", "#777777"];
  const xPix = (c: number) => 260 + ((c + 1) / 17) * (W - 520);
  const lineY = 290;
  const tableX = 260;
  const tableY = 430;
  const rowH = 52;

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 10} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={700} fill={INK}>
        SciPy linkage matrix Z — single linkage
      </text>
      <line x1={260} y1={lineY} x2={W - 260} y2={lineY} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
      {points.map((c, i) => {
        const lab = labels[i];
        const rep = repMap[lab];
        const color = SixColors[rep % SixColors.length];
        return (
          <g key={i}>
            <circle cx={xPix(c)} cy={lineY} r={10} fill={color} stroke={INK} strokeWidth={1.5} />
            <text x={xPix(c)} y={lineY - 20} textAnchor="middle" fontFamily={SANS} fontSize={20} fontWeight={700} fill={INK}>{names[i]}</text>
            <text x={xPix(c)} y={lineY + 22} textAnchor="middle" fontFamily={MONO} fontSize={15} fill={DIM}>{c}</text>
          </g>
        );
      })}
      <text x={tableX} y={tableY - 24} fontFamily={MONO} fontSize={20} fill={TEAL} fontWeight={700}>row  cluster1  cluster2  height  size</text>
      {Z_ROWS.map((zr, i) => {
        const visible = i <= stepIdx;
        const active = i === stepIdx;
        const y = tableY + i * rowH;
        return (
          <g key={i} opacity={visible ? 1 : 0.25}>
            {active ? <rect x={tableX - 10} y={y - 30} width={W - 2 * tableX + 20} height={rowH - 4} rx={8} fill={CORAL} fillOpacity={0.12} /> : null}
            {active ? <rect x={tableX - 10} y={y - 30} width={6} height={rowH - 4} rx={2} fill={CORAL} /> : null}
            <text x={tableX + 10} y={y} fontFamily={MONO} fontSize={24} fill={active ? CORAL : INK} fontWeight={active ? 700 : 400}>
              {i + 1}
            </text>
            <text x={tableX + 70} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[0]}</text>
            <text x={tableX + 170} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[1]}</text>
            <text x={tableX + 270} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[2]}</text>
            <text x={tableX + 370} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[3]}</text>
          </g>
        );
      })}
      <rect x={120} y={tableY + 5 * rowH + 20} width={W - 240} height={110} rx={12} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
      <text x={160} y={tableY + 5 * rowH + 58} fontFamily={SANS} fontSize={22} fill={INK}>{Z_ROWS[stepIdx].text}</text>
      <text x={160} y={tableY + 5 * rowH + 92} fontFamily={SANS} fontSize={18} fill={DIM}>
        Indices 0-5 are original observations; the first new cluster is 6; each merge creates the next index.
      </text>
      <text x={W / 2} y={CONTENT_BOTTOM - 8} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        Row {stepIdx + 1} of 5 · single linkage on A=0, B=1, C=3, D=8, E=9, F=15
      </text>
    </g>
  );
};

SCENES["zmatrices"] = ZMatricesScene;

/* ---------------- Divisive: top-down idea ---------------- */

const DivisiveTopdownScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 3;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  // left: agglomerative bottom-up; right: divisive top-down
  const leftX = 260, rightX = 1100;
  const cy = 520;
  const renderAgg = () => {
    // many small dots -> one big
    const pts = Array.from({ length: 9 }).map((_, i) => ({ x: leftX + (i % 3) * 60 - 60, y: cy + Math.floor(i / 3) * 60 - 60 }));
    return (
      <g>
        <text x={leftX + 60} y={CONTENT_TOP + 20} textAnchor="middle" fontFamily={SANS} fontSize={28} fontWeight={700} fill={TEAL}>Agglomerative</text>
        <text x={leftX + 60} y={CONTENT_TOP + 52} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>many singletons → merges</text>
        {stageIdx === 0 ? pts.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={14} fill={TEAL} stroke={INK} strokeWidth={1.2} />) : null}
        {stageIdx === 1 ? (
          <g>
            <circle cx={leftX + 30} cy={cy - 10} r={46} fill={TEAL} fillOpacity={0.35} stroke={TEAL} strokeWidth={2} />
            <circle cx={leftX + 90} cy={cy - 10} r={46} fill={CORAL} fillOpacity={0.35} stroke={CORAL} strokeWidth={2} />
            <circle cx={leftX + 60} cy={cy + 50} r={46} fill={"#2ca02c"} fillOpacity={0.35} stroke={"#2ca02c"} strokeWidth={2} />
          </g>
        ) : null}
        {stageIdx >= 2 ? (
          <circle cx={leftX + 60} cy={cy} r={90} fill={TEAL} fillOpacity={0.25} stroke={TEAL} strokeWidth={2.5} />
        ) : null}
      </g>
    );
  };
  const renderDiv = () => {
    return (
      <g>
        <text x={rightX} y={CONTENT_TOP + 20} textAnchor="middle" fontFamily={SANS} fontSize={28} fontWeight={700} fill={CORAL}>Divisive</text>
        <text x={rightX} y={CONTENT_TOP + 52} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>one cluster → splits</text>
        {stageIdx === 0 ? (
          <circle cx={rightX} cy={cy} r={90} fill={CORAL} fillOpacity={0.25} stroke={CORAL} strokeWidth={2.5} />
        ) : null}
        {stageIdx === 1 ? (
          <g>
            <circle cx={rightX - 60} cy={cy} r={56} fill={TEAL} fillOpacity={0.35} stroke={TEAL} strokeWidth={2} />
            <circle cx={rightX + 60} cy={cy} r={56} fill={CORAL} fillOpacity={0.35} stroke={CORAL} strokeWidth={2} />
          </g>
        ) : null}
        {stageIdx >= 2 ? (
          <g>
            <circle cx={rightX - 90} cy={cy - 30} r={40} fill={TEAL} fillOpacity={0.35} stroke={TEAL} strokeWidth={2} />
            <circle cx={rightX - 90} cy={cy + 40} r={40} fill={TEAL} fillOpacity={0.35} stroke={TEAL} strokeWidth={2} />
            <circle cx={rightX + 60} cy={cy} r={56} fill={CORAL} fillOpacity={0.35} stroke={CORAL} strokeWidth={2} />
          </g>
        ) : null}
      </g>
    );
  };
  return (
    <g>
      {renderAgg()}
      {renderDiv()}
      <line x1={W / 2} y1={CONTENT_TOP + 80} x2={W / 2} y2={CONTENT_BOTTOM - 40} stroke={INK} strokeOpacity={0.12} strokeWidth={1.4} />
    </g>
  );
};

SCENES["divisive_topdown"] = DivisiveTopdownScene;

/* ---------------- Divisive: baseline K-means ---------------- */

const DivisiveBaselineScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 2;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  // points in two natural groups
  const pts = [
    { x: 320, y: 420 }, { x: 360, y: 460 }, { x: 400, y: 400 }, { x: 440, y: 470 },
    { x: 900, y: 420 }, { x: 940, y: 460 }, { x: 980, y: 400 }, { x: 1020, y: 470 },
  ];

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 10} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={700} fill={INK}>Simple baseline: K-means with K = 2</text>
      <text x={W / 2} y={CONTENT_TOP + 46} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>Split the current cluster, then recurse on each part.</text>
      {/* panels */}
      <g>
        <text x={420} y={CONTENT_TOP + 90} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={TEAL}>Initialisation A</text>
        {pts.map((p, i) => (
          <circle key={i} cx={p.x} cy={p.y} r={16} fill={i < 4 ? TEAL : CORAL} stroke={INK} strokeWidth={1.2} />
        ))}
        {stageIdx >= 1 ? (
          <line x1={680} y1={360} x2={680} y2={560} stroke={INK} strokeWidth={2.5} strokeDasharray="8 6" />
        ) : null}
      </g>
      <g>
        <text x={1000} y={CONTENT_TOP + 90} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={CORAL}>Initialisation B</text>
        {pts.map((p, i) => (
          <circle key={i} cx={p.x + 580} cy={p.y} r={16} fill={i % 2 === 0 ? TEAL : CORAL} stroke={INK} strokeWidth={1.2} />
        ))}
        {stageIdx >= 1 ? (
          <line x1={1260} y1={360} x2={1260} y2={560} stroke={INK} strokeWidth={2.5} strokeDasharray="8 6" />
        ) : null}
      </g>
      {stageIdx >= 1 ? (
        <g>
          <rect x={180} y={CONTENT_BOTTOM - 120} width={W - 360} height={90} rx={12} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
          <text x={220} y={CONTENT_BOTTOM - 86} fontFamily={SANS} fontSize={20} fill={INK}>
            Different initialisations can split the same cluster in different ways.
          </text>
          <text x={220} y={CONTENT_BOTTOM - 56} fontFamily={SANS} fontSize={20} fill={INK}>
            Split heights need not be monotone, so the result may not form a conventional dendrogram.
          </text>
        </g>
      ) : null}
    </g>
  );
};

SCENES["divisive_baseline"] = DivisiveBaselineScene;

/* ---------------- Divisive: Macnaughton-Smith intro ---------------- */

const DivisiveMSScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 3;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 10} textAnchor="middle" fontFamily={SANS} fontSize={32} fontWeight={700} fill={INK}>Macnaughton-Smith splinter-group procedure</text>
      <text x={W / 2} y={CONTENT_TOP + 46} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>A deterministic divisive splitting rule.</text>

      {/* groups visual */}
      <g>
        <rect x={180} y={CONTENT_TOP + 90} width={760} height={260} rx={16} fill={PANEL} fillOpacity={0.9} stroke={TEAL} strokeOpacity={0.3} strokeWidth={1.6} />
        <text x={560} y={CONTENT_TOP + 124} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={TEAL}>G — observations still in the original group</text>
        <rect x={1000} y={CONTENT_TOP + 90} width={740} height={260} rx={16} fill={PANEL} fillOpacity={0.9} stroke={CORAL} strokeOpacity={0.3} strokeWidth={1.6} />
        <text x={1370} y={CONTENT_TOP + 124} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={CORAL}>H — new splinter group</text>
      </g>

      {/* score formula */}
      <rect x={180} y={CONTENT_TOP + 380} width={W - 360} height={150} rx={12} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
      <text x={W / 2} y={CONTENT_TOP + 420} textAnchor="middle" fontFamily={MONO} fontSize={26} fill={INK}>
        s(i) = (1/(|G|-1)) sum over j in G, j != i of d(i,j)  -  (1/|H|) sum over j in H of d(i,j)
      </text>
      <text x={W / 2} y={CONTENT_TOP + 460} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        average dissimilarity to the rest of G  minus  average dissimilarity to H
      </text>
      <text x={W / 2} y={CONTENT_TOP + 500} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        A positive score means the observation is, on average, closer to H.
      </text>

      {/* steps */}
      <g>
        {[
          "1. Find the observation with the largest average dissimilarity to the rest of G; move it to H.",
          "2. For each remaining observation, compute s(i).",
          "3. Move the observation with the largest positive score to H.",
          "4. Recalculate scores and repeat.",
          "5. Stop when the largest remaining score is non-positive.",
        ].map((step, i) => {
          const visible = i <= stageIdx * 1 + (stageIdx >= 2 ? 2 : 0);
          // reveal progressively: stage 0 -> first 2 steps, stage1 -> 4, stage2 -> all
          const show = stageIdx === 0 ? i < 2 : stageIdx === 1 ? i < 4 : true;
          return show ? (
            <text key={i} x={200} y={CONTENT_TOP + 560 + i * 30} fontFamily={SANS} fontSize={20} fill={INK}>
              {step}
            </text>
          ) : null;
        })}
      </g>
    </g>
  );
};

SCENES["divisive_ms"] = DivisiveMSScene;
// build 0
