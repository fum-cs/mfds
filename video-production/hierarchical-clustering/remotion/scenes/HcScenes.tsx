import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM, PAPER, INK, DIM, TEAL, CORAL, GOLD, BLUE, SANS, MONO, PANEL } from "../theme";
import { clamp01, smooth, makePlot, PlotPanel, lerp } from "../lib";
import bridgeRaw from "../data/bridge_stages.json";
import sixRaw from "../data/sixobs_stages.json";
import nineRaw from "../data/nine_images.json";
import nineTreeRaw from "../data/nine_tree.json";
import kmeansRaw from "../data/kmeans_demo.json";

const BD = bridgeRaw as any;
const SD = sixRaw as any;
const ND = nineRaw as any;
const NTD = nineTreeRaw as any;
const KD = kmeansRaw as any;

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

/* ---------------- Title intro scene (no blank opening) ---------------- */

const TitleIntroScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const op = 1;
  // dendrogram illustration on the right
  const leaves = ["A", "B", "C", "D", "E", "F"];
  const leafX = [300, 420, 540, 660, 780, 900].map((v) => v + 900);
  const baseY = 720;
  const h1 = 560, h2 = 560, h3 = 480, h4 = 360, h5 = 280;
  return (
    <g opacity={op}>
      <text x={420} y={CONTENT_TOP + 120} textAnchor="middle" fontFamily={SANS} fontSize={62} fontWeight={700} fill={INK}>
        Hierarchical Clustering
      </text>
      <text x={560} y={CONTENT_TOP + 170} textAnchor="middle" fontFamily={SANS} fontSize={24} fill={TEAL}>
        Nested partitions · Agglomerative and divisive strategies · Dendrograms
      </text>
      <line x1={200} y1={CONTENT_TOP + 200} x2={640} y2={CONTENT_TOP + 200} stroke={CORAL} strokeWidth={3} />
      {/* dendrogram */}
      <g>
        {/* leaves */}
        {leaves.map((name, i) => (
          <g key={name}>
            <line x1={leafX[i]} y1={baseY} x2={leafX[i]} y2={baseY + 20} stroke={INK} strokeWidth={1.6} />
            <text x={leafX[i]} y={baseY + 46} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>{name}</text>
          </g>
        ))}
        {/* merges */}
        <polyline points={`${leafX[0]},${baseY} ${leafX[0]},${h1} ${leafX[1]},${h1} ${leafX[1]},${baseY}`} fill="none" stroke={TEAL} strokeWidth={2.4} />
        <polyline points={`${leafX[3]},${baseY} ${leafX[3]},${h2} ${leafX[4]},${h2} ${leafX[4]},${baseY}`} fill="none" stroke={TEAL} strokeWidth={2.4} />
        <polyline points={`${leafX[2]},${baseY} ${leafX[2]},${h3} ${((leafX[0]+leafX[1])/2)},${h3} ${((leafX[0]+leafX[1])/2)},${h1}`} fill="none" stroke={GOLD} strokeWidth={2.4} />
        <polyline points={`${((leafX[3]+leafX[4])/2)},${h2} ${((leafX[3]+leafX[4])/2)},${h4} ${((leafX[0]+leafX[2])/2)},${h4} ${((leafX[0]+leafX[2])/2)},${h3}`} fill="none" stroke={CORAL} strokeWidth={2.4} />
        <polyline points={`${leafX[5]},${baseY} ${leafX[5]},${h5} ${((leafX[3]+leafX[4]+leafX[0]+leafX[2])/4)},${h5} ${((leafX[3]+leafX[4]+leafX[0]+leafX[2])/4)},${h4}`} fill="none" stroke={BLUE} strokeWidth={2.4} />
      </g>
      <text x={1380} y={CONTENT_BOTTOM - 20} textAnchor="middle" fontFamily={SANS} fontSize={22} fill={DIM}>
        Leaves: observations · Height: merge dissimilarity
      </text>
    </g>
  );
};

SCENES["title"] = TitleIntroScene;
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
            <text x={px + panelW / 2} y={py + panelH + 4} textAnchor="middle" fontFamily={MONO} fontSize={22} fill={DIM}>
              {mergesDone} merges · {remaining} clusters
            </text>
          </g>
        );
      })}
      {/* legend */}
      <g>
        <rect x={W / 2 - 230} y={CONTENT_BOTTOM - 46} width={460} height={40} rx={10} fill={PANEL} fillOpacity={0.9} stroke={INK} strokeOpacity={0.12} strokeWidth={1.2} />
        <text x={W / 2} y={CONTENT_BOTTOM - 20} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>
          Same color = same current cluster
        </text>
      </g>
      <text x={W / 2} y={CONTENT_BOTTOM - 70} textAnchor="middle" fontFamily={SANS} fontSize={22} fill={DIM}>
        Both panels use the same data and merge count; only the linkage rule differs.
      </text>
      {/* annotations */}
      <text x={startX + panelW / 2} y={topY - 4} textAnchor="middle" fontFamily={SANS} fontSize={19} fill={TEAL}>
        minimum cross-cluster distance
      </text>
      <text x={startX + panelW + gap + panelW / 2} y={topY - 4} textAnchor="middle" fontFamily={SANS} fontSize={19} fill={CORAL}>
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
        <line x1={260} y1={lineY} x2={W - 260} y2={lineY} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
        {Array.from({ length: 17 }).map((_, i) => {
          const v = i - 1;
          if (v < 0 || v > 16) return null;
          const x = xPix(v);
          return <line key={i} x1={x} y1={lineY - 8} x2={x} y2={lineY + 8} stroke={DIM} strokeOpacity={0.5} strokeWidth={1} />;
        })}
        {[0, 3, 8, 15].map((v) => (
          <text key={v} x={xPix(v)} y={lineY + 34} textAnchor="middle" fontFamily={MONO} fontSize={22} fill={DIM}>{v}</text>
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
              <text x={xPix(c)} y={lineY + 62} textAnchor="middle" fontFamily={MONO} fontSize={22} fill={DIM}>{c}</text>
            </g>
          );
        })}
        {/* merge height */}
        <text x={W - 120} y={CONTENT_TOP + 60} textAnchor="end" fontFamily={MONO} fontSize={24} fill={CORAL} fontWeight={700}>
          {stageIdx === 0 ? "initial: 6 clusters" : `merge ${stageIdx}: height = ${height}`}
        </text>
        {stageIdx > 0 && mergeInfo ? (
          <text x={W - 120} y={CONTENT_TOP + 92} textAnchor="end" fontFamily={SANS} fontSize={22} fill={DIM}>
            merged clusters {mergeInfo[0]}, {mergeInfo[1]} → size {mergeInfo[2]}
          </text>
        ) : null}
        <text x={W / 2} y={CONTENT_BOTTOM - 10} textAnchor="middle" fontFamily={SANS} fontSize={22} fill={DIM}>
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

const ZMERGES = [
  { a: 0, b: 1, h: 1, newId: 6, members: [0, 1] },
  { a: 3, b: 4, h: 1, newId: 7, members: [3, 4] },
  { a: 2, b: 6, h: 2, newId: 8, members: [0, 1, 2] },
  { a: 7, b: 8, h: 5, newId: 9, members: [0, 1, 2, 3, 4] },
  { a: 5, b: 9, h: 6, newId: 10, members: [0, 1, 2, 3, 4, 5] },
];

const ZMatricesScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 5;
  const { idx: stepIdx } = stageIndex(local, duration, nStages, 0.5);
  const done = stepIdx + 1;

  const names = SD.names as string[];
  const obsPos = [0, 1, 3, 8, 9, 15];
  const leafX = (c: number) => 1080 + (c / 15) * 700;
  const SixColors = [TEAL, CORAL, GOLD, BLUE, "#2ca02c", "#777777"];

  const clusterOf: number[] = [0, 1, 2, 3, 4, 5];
  const clusterMembers: Record<number, number[]> = { 0: [0], 1: [1], 2: [2], 3: [3], 4: [4], 5: [5] };
  const clusterHeight: Record<number, number> = { 0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0 };
  const clusterX: Record<number, number> = {};
  for (let i = 0; i < 6; i++) clusterX[i] = leafX(obsPos[i]);
  for (let m = 0; m < done; m++) {
    const mg = ZMERGES[m];
    const newId = mg.newId;
    const members = mg.members;
    clusterMembers[newId] = members;
    clusterHeight[newId] = mg.h;
    clusterX[newId] = members.reduce((s, i) => s + leafX(obsPos[i]), 0) / members.length;
    members.forEach((i) => { clusterOf[i] = newId; });
  }
  const groups: Record<number, number[]> = {};
  clusterOf.forEach((cl, i) => {
    if (!groups[cl]) groups[cl] = [];
    groups[cl].push(i);
  });

  const tableX = 120;
  const tableY = 340;
  const rowH = 50;
  const lineY = 735;

  const dendroTop = 430;
  const dendroBottom = 700;
  const hScale = (h: number) => dendroBottom - (h / 6) * (dendroBottom - dendroTop);

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 6} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={700} fill={INK}>
        SciPy linkage matrix Z — single linkage
      </text>
      {/* LEFT: Z matrix */}
      <text x={tableX} y={tableY - 40} fontFamily={MONO} fontSize={20} fill={TEAL} fontWeight={700}>
        row   c1   c2   height   size
      </text>
      {Z_ROWS.map((zr, i) => {
        const visible = i < done;
        const active = i === stepIdx;
        const y = tableY + i * rowH;
        return (
          <g key={i} opacity={visible ? 1 : 0.3}>
            {active ? <rect x={tableX - 6} y={y - 28} width={560} height={rowH - 6} rx={8} fill={CORAL} fillOpacity={0.12} /> : null}
            {active ? <rect x={tableX - 6} y={y - 28} width={5} height={rowH - 6} rx={2} fill={CORAL} /> : null}
            <text x={tableX + 8} y={y} fontFamily={MONO} fontSize={24} fill={active ? CORAL : INK} fontWeight={active ? 700 : 400}>{i + 1}</text>
            <text x={tableX + 70} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[0]}</text>
            <text x={tableX + 140} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[1]}</text>
            <text x={tableX + 220} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[2]}</text>
            <text x={tableX + 320} y={y} fontFamily={MONO} fontSize={24} fill={INK}>{zr.row[3]}</text>
          </g>
        );
      })}
      {(() => {
        const txt = Z_ROWS[stepIdx].text;
        const lines = txt.split(". ").map((s, i, arr) => (i < arr.length - 1 ? s + "." : s));
        const boxW = 760;
        const boxH = 36 + lines.length * 26 + 30;
        const boxY = tableY + 5 * rowH + 12;
        return (
          <g>
            <rect x={tableX - 6} y={boxY} width={boxW} height={boxH} rx={10} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
            {lines.map((ln, i) => (
              <text key={i} x={tableX + 8} y={boxY + 30 + i * 26} fontFamily={SANS} fontSize={20} fill={INK}>{ln}</text>
            ))}
            <text x={tableX + 8} y={boxY + 30 + lines.length * 26 + 4} fontFamily={SANS} fontSize={16} fill={DIM}>
              Indices 0-5 are observations; new clusters start at 6.
            </text>
          </g>
        );
      })()}
      {/* RIGHT: number line (compact) */}
      <line x1={1000} y1={lineY} x2={1840} y2={lineY} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
      {obsPos.map((c, i) => {
        const cl = clusterOf[i];
        const rep = Math.min(...clusterMembers[cl]);
        const color = SixColors[rep % SixColors.length];
        const x = leafX(c);
        return (
          <g key={i}>
            <circle cx={x} cy={lineY} r={10} fill={color} stroke={INK} strokeWidth={1.4} />
            <text x={x} y={lineY - 22} textAnchor="middle" fontFamily={SANS} fontSize={20} fontWeight={700} fill={INK}>{names[i]}</text>
            <text x={x} y={lineY + 62} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={DIM}>{i}</text>
          </g>
        );
      })}
      {/* cluster id labels above spans */}
      {Object.keys(groups).map((ck) => {
        const cl = Number(ck);
        const idxs = groups[cl];
        const xs = idxs.map((i) => leafX(obsPos[i]));
        const minx = Math.min(...xs);
        const maxx = Math.max(...xs);
        const midx = (minx + maxx) / 2;
        const rep = Math.min(...clusterMembers[cl]);
        const color = SixColors[rep % SixColors.length];
        const memberLetters = clusterMembers[cl].map((i) => names[i]).join(",");
        const label = cl >= 6 ? `${cl}: {${memberLetters}}` : names[cl];
        return (
          <g key={cl}>
            <rect x={minx - 14} y={lineY + 14} width={maxx - minx + 28} height={26} rx={6} fill={PANEL} fillOpacity={0.85} stroke={color} strokeOpacity={0.6} strokeWidth={1.2} />
            <text x={midx} y={lineY + 34} textAnchor="middle" fontFamily={MONO} fontSize={18} fontWeight={700} fill={color}>{label}</text>
          </g>
        );
      })}
      {/* RIGHT: dendrogram */}
      {ZMERGES.slice(0, done).map((mg, mi) => {
        const cx1 = mg.a < 6 ? leafX(obsPos[mg.a]) : clusterX[mg.a];
        const cx2 = mg.b < 6 ? leafX(obsPos[mg.b]) : clusterX[mg.b];
        const yh = hScale(mg.h);
        const childH1 = mg.a < 6 ? dendroBottom : hScale(clusterHeight[mg.a]);
        const childH2 = mg.b < 6 ? dendroBottom : hScale(clusterHeight[mg.b]);
        return (
          <g key={mi}>
            <line x1={cx1} y1={childH1} x2={cx1} y2={yh} stroke={INK} strokeWidth={2.4} />
            <line x1={cx2} y1={childH2} x2={cx2} y2={yh} stroke={INK} strokeWidth={2.4} />
            <line x1={cx1} y1={yh} x2={cx2} y2={yh} stroke={INK} strokeWidth={2.4} />
            <text x={(cx1 + cx2) / 2} y={yh - 8} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={CORAL} fontWeight={700}>{mg.h}</text>
          </g>
        );
      })}
      <text x={1420} y={CONTENT_BOTTOM - 8} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>
        Row {done} of 5 · single linkage · A=0 B=1 C=3 D=8 E=9 F=15
      </text>
    </g>
  );
};

SCENES["zmatrices"] = ZMatricesScene;

/* ---------------- Divisive: hierarchical comparison (sequential panels) ---------------- */

const AGG = NTD.agg as any;
const DIV = NTD.div as any;
const AGG_LEAVES = AGG.leaf_order as number[];
const DIV_LEAVES = DIV.leaf_order as number[];
const AGG_MERGES = AGG.merges as any[];
const DIV_NODES = DIV.nodes as any[];
const DIV_ROOT = DIV.root as number;

const DivisiveTopdownScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const aggStages = ND.agg_stages as number[][];
  const divStages = ND.div_stages as number[][];
  const names = ND.names as string[];
  const images = ND.images as string[];
  const totalStages = aggStages.length + divStages.length;
  const { idx: stageIdx } = stageIndex(local, duration, totalStages, 0.5);
  const phase = stageIdx < aggStages.length ? 0 : 1;
  const aggStage = phase === 0 ? stageIdx : aggStages.length - 1;
  const divStage = phase === 0 ? 0 : stageIdx - aggStages.length;

  // ---- Agglomerative panel (left) ----
  const leftX = 60;
  const panelW = 860;
  const panelY = CONTENT_TOP + 50;
  const panelH = 620;
  const aggLeafY = panelY + panelH - 70;
  const aggTop = panelY + 30;
  const aggMaxH = Math.max(...AGG_MERGES.map((m: any) => m.h as number));
  const aggHScale = (h: number) => aggLeafY - (h / aggMaxH) * (aggLeafY - aggTop);
  const aggLeafX = (i: number) => leftX + 40 + i * ((panelW - 80) / (AGG_LEAVES.length - 1));
  const leafPosAgg: Record<number, number> = {};
  AGG_LEAVES.forEach((leaf, i) => { leafPosAgg[leaf] = aggLeafX(i); });
  const mergeByIdAgg: Record<number, any> = {};
  AGG_MERGES.forEach((m: any) => { mergeByIdAgg[m.new] = m; });
  const clusterXAgg = (cid: number): number => {
    if (cid < ND.names.length) return leafPosAgg[cid];
    const m = mergeByIdAgg[cid];
    return aggLeafX(AGG_LEAVES.indexOf? 0 : 0);
  };
  // compute x for internal cluster as mean leaf positions of its members
  const aggMembers: Record<number, number[]> = {};
  for (let i = 0; i < ND.names.length; i++) aggMembers[i] = [i];
  AGG_MERGES.forEach((m: any) => {
    aggMembers[m.new] = [...aggMembers[m.a], ...aggMembers[m.b]];
  });
  const aggClusterX = (cid: number): number => {
    const ms = aggMembers[cid];
    const xs = ms.map((i: number) => leafPosAgg[i]);
    return xs.reduce((s: number, v: number) => s + v, 0) / xs.length;
  };
  const aggClusterY = (cid: number): number => {
    if (cid < ND.names.length) return aggLeafY;
    return aggHScale(mergeByIdAgg[cid].h);
  };

  const aggMergesToShow = AGG_MERGES.slice(0, aggStage);

  // ---- Divisive panel (right) ----
  const rightX = 1000;
  const rPanelW = 860;
  const divLeafY = panelY + panelH - 70;
  const divTop = panelY + 30;
  const levelH = 90;
  const divLeafX = (i: number) => rightX + 40 + i * ((rPanelW - 80) / (DIV_LEAVES.length - 1));
  const leafPosDiv: Record<number, number> = {};
  DIV_LEAVES.forEach((leaf, i) => { leafPosDiv[leaf] = divLeafX(i); });
  const divMembersOf = (node: any) => node.members as number[];
  const divNodeX = (node: any) => {
    const ms = node.members as number[];
    const xs = ms.map((i: number) => leafPosDiv[i]);
    return xs.reduce((s: number, v: number) => s + v, 0) / xs.length;
  };
  let divNodeY = (node: any) => divTop + node.depth * levelH;

  // render nodes whose split_stage <= divStage (creation). Root split_stage 0.
  const divNodesToShow = DIV_NODES.filter((n: any) => n.split_stage <= divStage);

  const thumbW = 26, thumbH = 20, thumbGap = 2;

  // Stagger vertically any node boxes that overlap horizontally, preserving fixed leaf positions.
  const offsets = DIV_NODES.map(() => 0);
  const byDepth: Record<number, number[]> = {};
  DIV_NODES.forEach((node: any, i: number) => {
    if (!byDepth[node.depth]) byDepth[node.depth] = [];
    byDepth[node.depth].push(i);
  });
  Object.keys(byDepth).forEach((ds) => {
    const depth = Number(ds);
    const idxs = byDepth[depth].slice().sort((a, b) => divNodeX(DIV_NODES[a]) - divNodeX(DIV_NODES[b]));
    const placed: { left: number; right: number; top: number; bottom: number }[] = [];
    idxs.forEach((idx) => {
      const node = DIV_NODES[idx];
      const ms = node.members as number[];
      const w = ms.length * (thumbW + thumbGap) + 8;
      const h = thumbH + 16;
      const x = divNodeX(node);
      const base = divTop + depth * levelH;
      let shift = 0;
      for (let tries = 0; tries < 4; tries++) {
        const y = base + shift;
        const r = { left: x - w / 2, right: x + w / 2, top: y - 12, bottom: y - 12 + h };
        const hit = placed.some((p) => r.left < p.right && p.left < r.right && r.top < p.bottom && p.top < r.bottom);
        if (!hit) break;
        shift += 44;
      }
      offsets[idx] = shift;
      const y = base + shift;
      placed.push({ left: x - w / 2, right: x + w / 2, top: y - 12, bottom: y - 12 + h });
    });
  });
  divNodeY = (node: any) => divTop + node.depth * levelH + offsets[DIV_NODES.indexOf(node)];

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 6} textAnchor="middle" fontFamily={SANS} fontSize={30} fontWeight={700} fill={INK}>
        Same nine images, two hierarchical strategies
      </text>
      <text x={W / 2} y={CONTENT_TOP + 36} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        {phase === 0 ? "Phase 1 · Agglomerative (average): bottom-up merges" : "Phase 2 · Divisive (Macnaughton-Smith): top-down splits"}
      </text>

      {/* Left panel title */}
      <text x={leftX + panelW / 2} y={panelY + 18} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={TEAL}>
        Agglomerative (average) · {new Set((aggStage < aggStages.length ? aggStages[aggStage] : aggStages[aggStages.length-1])).size} clusters
      </text>
      {/* Agg dendrogram lines */}
      <g>
        {aggMergesToShow.map((m: any, mi: number) => {
          const xParent = aggClusterX(m.new);
          const yParent = aggClusterY(m.new);
          const xL = aggClusterX(m.a);
          const yL = aggClusterY(m.a);
          const xR = aggClusterX(m.b);
          const yR = aggClusterY(m.b);
          return (
            <g key={mi}>
              <line x1={xL} y1={yL} x2={xL} y2={yParent} stroke={TEAL} strokeWidth={2.2} />
              <line x1={xR} y1={yR} x2={xR} y2={yParent} stroke={TEAL} strokeWidth={2.2} />
              <line x1={xL} y1={yParent} x2={xR} y2={yParent} stroke={TEAL} strokeWidth={2.2} />
              <text x={(xL + xR) / 2} y={yParent - 6} textAnchor="middle" fontFamily={MONO} fontSize={14} fill={CORAL} fontWeight={700}>{m.h.toFixed(2)}</text>
            </g>
          );
        })}
        {/* leaves: images */}
        {AGG_LEAVES.map((leaf, i) => {
          const x = aggLeafX(i);
          return (
            <g key={leaf}>
              <image href={staticFile(images[leaf])} x={x - thumbW / 2 - 6} y={aggLeafY + 8} width={thumbW + 12} height={thumbH + 8} preserveAspectRatio="xMidYMid slice" />
              <rect x={x - thumbW / 2 - 6} y={aggLeafY + 8} width={thumbW + 12} height={thumbH + 8} fill="none" stroke={INK} strokeWidth={1} rx={4} />
              <text x={x} y={aggLeafY + thumbH + 28} textAnchor="middle" fontFamily={SANS} fontSize={14} fontWeight={700} fill={INK}>{names[leaf]}</text>
            </g>
          );
        })}
      </g>
      <text x={leftX + panelW / 2} y={panelY + panelH + 10} textAnchor="middle" fontFamily={SANS} fontSize={16} fill={DIM}>
        Stage {aggStage + 1} of {aggStages.length} · bottom-up merges
      </text>

      {/* Right panel title */}
      <text x={rightX + rPanelW / 2} y={panelY + 18} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={CORAL}>
        Divisive (Macnaughton-Smith) · {divStage === 0 ? 1 : new Set(divStages[divStage]).size} clusters
      </text>
      {/* Divisive tree */}
      <g>
        {/* edges */}
        {divNodesToShow.map((node: any, ni: number) => {
          // draw edge from parent if exists
          return null;
        })}
        {DIV_NODES.map((node: any, ni: number) => {
          if (node.children.length === 0) return null;
          const parentShown = divNodesToShow.includes(node);
          if (!parentShown) return null;
          return node.children.map((ci: number) => {
            const child = DIV_NODES[ci];
            const childShown = divNodesToShow.includes(child);
            if (!childShown) return null;
            const x1 = divNodeX(node);
            const y1 = divNodeY(node) + 16;
            const x2 = divNodeX(child);
            const y2 = divNodeY(child) - 4;
            return (
              <line key={`${ni}-${ci}`} x1={x1} y1={y1} x2={x2} y2={y2} stroke={CORAL} strokeWidth={2} />
            );
          });
        })}
        {/* nodes */}
        {divNodesToShow.map((node: any, ni: number) => {
          const x = divNodeX(node);
          const y = divNodeY(node);
          const ms = node.members as number[];
          const w = ms.length * (thumbW + thumbGap) + 8;
          const isNew = node.split_stage === divStage;
          return (
            <g key={ni}>
              <rect x={x - w / 2} y={y - 12} width={w} height={thumbH + 16} rx={6}
                fill={PANEL} fillOpacity={0.95} stroke={isNew ? CORAL : TEAL} strokeWidth={isNew ? 3 : 1.4} />
              {ms.map((leaf: number, mi: number) => (
                <image key={leaf} href={staticFile(images[leaf])}
                  x={x - w / 2 + 4 + mi * (thumbW + thumbGap)} y={y - 8}
                  width={thumbW} height={thumbH} preserveAspectRatio="xMidYMid slice" />
              ))}
              {node.is_leaf ? (
                <text x={x} y={y + thumbH + 18} textAnchor="middle" fontFamily={SANS} fontSize={12} fontWeight={700} fill={INK}>
                  {names[ms[0]]}
                </text>
              ) : null}
            </g>
          );
        })}
      </g>
      <text x={rightX + rPanelW / 2} y={panelY + panelH + 10} textAnchor="middle" fontFamily={SANS} fontSize={16} fill={DIM}>
        Stage {divStage + 1} of {divStages.length} · top-down splits
      </text>

      <text x={W / 2} y={CONTENT_BOTTOM - 8} textAnchor="middle" fontFamily={SANS} fontSize={16} fill={DIM}>
        Both use the same 24-dim CIELAB histograms · agglomerative then divisive (sequential)
      </text>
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

  const points = KD.points as number[];
  const histA = KD.initA.history as any[];
  const histB = KD.initB.history as any[];

  // show init + a few iterations
  const iterA = Math.min(histA.length - 1, Math.max(0, stageIdx * 2));
  const iterB = Math.min(histB.length - 1, Math.max(0, stageIdx * 2));
  const curA = histA[iterA];
  const curB = histB[iterB];

  const xScale = (v: number) => 260 + (v / 11) * 360; // panel A
  const xScaleB = (v: number) => 1040 + (v / 11) * 360; // panel B
  const yBase = 620;

  const renderPanel = (xScaleFn: (v:number)=>number, hist: any, cur: any, title: string, color: string, initLabel: string, iter: number) => (
    <g>
      <text x={xScaleFn(6)} y={CONTENT_TOP + 60} textAnchor="middle" fontFamily={SANS} fontSize={26} fontWeight={700} fill={color}>{title}</text>
      <text x={xScaleFn(6)} y={CONTENT_TOP + 88} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>{initLabel}</text>
      {/* number line */}
      <line x1={xScaleFn(0)} y1={yBase} x2={xScaleFn(10)} y2={yBase} stroke={INK} strokeOpacity={0.3} strokeWidth={1.4} />
      {/* points colored by assignment */}
      {points.map((p, i) => {
        const a = cur.assign[i];
        const c = a === 0 ? TEAL : CORAL;
        return <circle key={i} cx={xScaleFn(p)} cy={yBase} r={12} fill={c} stroke={INK} strokeWidth={1.4} />;
      })}
      {/* centroids */}
      {cur.centroids.map((cc: number, k: number) => (
        <g key={k}>
          <line x1={xScaleFn(cc)} y1={yBase - 26} x2={xScaleFn(cc)} y2={yBase + 26} stroke={k === 0 ? TEAL : CORAL} strokeWidth={3} />
          <text x={xScaleFn(cc)} y={yBase - 34} textAnchor="middle" fontFamily={MONO} fontSize={18} fontWeight={700} fill={k === 0 ? TEAL : CORAL}>{cc.toFixed(2)}</text>
        </g>
      ))}
      <text x={xScaleFn(6)} y={yBase + 60} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        iteration {iter} of {hist.length - 1}
      </text>
    </g>
  );

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 20} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>
        To split a selected cluster, run K-means with K = 2. Result depends on initialisation.
      </text>
      {renderPanel(xScale, histA, curA, "Initialisation A", TEAL, "centroids start at 0 and 2", iterA)}
      {renderPanel(xScaleB, histB, curB, "Initialisation B", CORAL, "centroids start at 4 and 6", iterB)}
      {stageIdx >= 1 ? (
        <g>
          <rect x={180} y={CONTENT_BOTTOM - 130} width={W - 360} height={100} rx={12} fill={PANEL} fillOpacity={0.94} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
          <text x={220} y={CONTENT_BOTTOM - 96} fontFamily={SANS} fontSize={20} fill={INK}>
            Both panels show the same 12 points. Different initial centroids lead to different final splits.
          </text>
          <text x={220} y={CONTENT_BOTTOM - 66} fontFamily={SANS} fontSize={20} fill={INK}>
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

  const obs = ["A", "B", "C", "D", "E", "F"];
  const obsX = [0, 1, 2, 3, 4, 5];
  // G holds remaining; H splinter. Stage 0: all in G, H empty. Stage1: A moved to H. Stage2: B moved to H.
  let inH: string[] = [];
  if (stageIdx >= 1) inH = ["A"];
  if (stageIdx >= 2) inH = ["A", "B"];
  const inG = obs.filter((o) => !inH.includes(o));

  const gX = 200, gW = 740, gY = CONTENT_TOP + 90, gH = 280;
  const hX = 980, hW = 740, hY = CONTENT_TOP + 90, hH = 280;

  return (
    <g>
      <text x={W / 2} y={CONTENT_TOP + 6} textAnchor="middle" fontFamily={SANS} fontSize={32} fontWeight={700} fill={INK}>Macnaughton-Smith splinter-group procedure</text>
      <text x={W / 2} y={CONTENT_TOP + 40} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>A deterministic divisive splitting rule.</text>

      <g>
        <rect x={gX} y={gY} width={gW} height={gH} rx={16} fill={PANEL} fillOpacity={0.9} stroke={TEAL} strokeOpacity={0.3} strokeWidth={1.6} />
        <text x={gX + gW / 2} y={gY + 34} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={TEAL}>G — observations still in the original group</text>
        {inG.map((o, i) => (
          <g key={o}>
            <circle cx={gX + 60 + i * 110} cy={gY + 150} r={26} fill={TEAL} fillOpacity={0.35} stroke={TEAL} strokeWidth={2} />
            <text x={gX + 60 + i * 110} y={gY + 158} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>{o}</text>
          </g>
        ))}
        <rect x={hX} y={hY} width={hW} height={hH} rx={16} fill={PANEL} fillOpacity={0.9} stroke={CORAL} strokeOpacity={0.3} strokeWidth={1.6} />
        <text x={hX + hW / 2} y={hY + 34} textAnchor="middle" fontFamily={SANS} fontSize={24} fontWeight={700} fill={CORAL}>H — new splinter group</text>
        {inH.length === 0 ? (
          <text x={hX + hW / 2} y={hY + 150} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>(empty)</text>
        ) : inH.map((o, i) => (
          <g key={o}>
            <circle cx={hX + 60 + i * 110} cy={hY + 150} r={26} fill={CORAL} fillOpacity={0.35} stroke={CORAL} strokeWidth={2} />
            <text x={hX + 60 + i * 110} y={hY + 158} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={INK}>{o}</text>
          </g>
        ))}
      </g>

      {/* formula via LaTeX SVG */}
      <image href={staticFile("eq/mss_score.svg")} x={360} y={CONTENT_TOP + 400} width={1200} height={160} preserveAspectRatio="xMidYMid meet" />

      <text x={W / 2} y={CONTENT_TOP + 580} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>
        average dissimilarity to the rest of G  minus  average dissimilarity to H
      </text>
      <text x={W / 2} y={CONTENT_TOP + 620} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>
        A positive score means the observation is, on average, closer to H.
      </text>

      <g>
        {[
          "1. Find the observation with the largest average dissimilarity to the rest of G; move it to H.",
          "2. For each remaining observation, compute s(i).",
          "3. Move the observation with the largest positive score to H.",
          "4. Recalculate scores and repeat.",
          "5. Stop when the largest remaining score is non-positive.",
        ].map((step, i) => {
          const show = stageIdx === 0 ? i < 2 : stageIdx === 1 ? i < 4 : true;
          return show ? (
            <text key={i} x={200} y={CONTENT_TOP + 680 + i * 32} fontFamily={SANS} fontSize={20} fill={INK}>
              {step}
            </text>
          ) : null;
        })}
      </g>
    </g>
  );
};

SCENES["divisive_ms"] = DivisiveMSScene;

/* ---------------- Merged linkage scene ---------------- */

const MergedLinkageScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 4;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  return (
    <g>
      <foreignObject x={80} y={CONTENT_TOP} width={W - 160} height={400}>
        <div style={{ width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <img src={staticFile("diagrams/linkage.png")} style={{ maxWidth: "100%", maxHeight: "100%", objectFit: "contain" }} />
        </div>
      </foreignObject>
      {stageIdx >= 2 && (
        <g>
          <rect x={100} y={CONTENT_BOTTOM - 260} width={W - 200} height={250} rx={14} fill={PAPER} fillOpacity={0.96} stroke={INK} strokeOpacity={0.14} strokeWidth={1.4} />
          {/* labels */}
          <text x={386} y={CONTENT_BOTTOM - 240} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={TEAL}>Single linkage</text>
          <text x={960} y={CONTENT_BOTTOM - 240} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={CORAL}>Complete linkage</text>
          <text x={1533} y={CONTENT_BOTTOM - 240} textAnchor="middle" fontFamily={SANS} fontSize={22} fontWeight={700} fill={BLUE}>Average linkage</text>
          <image href={staticFile("eq/linkage_single.svg")} x={386 - 228} y={CONTENT_BOTTOM - 215} width={457} height={90} preserveAspectRatio="xMidYMid meet" />
          <image href={staticFile("eq/linkage_complete.svg")} x={960 - 256} y={CONTENT_BOTTOM - 215} width={513} height={90} preserveAspectRatio="xMidYMid meet" />
          <image href={staticFile("eq/linkage_average.svg")} x={1533 - 276} y={CONTENT_BOTTOM - 215} width={553} height={90} preserveAspectRatio="xMidYMid meet" />
          <text x={180} y={CONTENT_BOTTOM - 95} fontFamily={SANS} fontSize={20} fill={DIM}>Single: closest cross-pair · Complete: farthest cross-pair · Average: all cross-pairs equally.</text>
          <text x={180} y={CONTENT_BOTTOM - 65} fontFamily={SANS} fontSize={20} fill={DIM}>Same two clusters G and H; only the rule for combining distances changes.</text>
        </g>
      )}
      <text x={W / 2} y={CONTENT_TOP + 430} textAnchor="middle" fontFamily={SANS} fontSize={18} fill={DIM}>
        Stage {stageIdx + 1} of {nStages}: {stageIdx === 0 ? "all cross-pairs" : stageIdx === 1 ? "closest and farthest pairs" : stageIdx === 2 ? "average over all pairs" : "formulas"}
      </text>
    </g>
  );
};

SCENES["linkage"] = MergedLinkageScene;

// sixobs_title_complete relies on the generic VideoFrame heading only.
const TitleOnlyScene: React.FC<{ t: number; data: any; scene: any; index: number }> = () => null;
SCENES["sixobs_title_complete"] = TitleOnlyScene;


// build 0
