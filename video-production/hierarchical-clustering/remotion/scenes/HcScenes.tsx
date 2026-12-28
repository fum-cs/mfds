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

const ids = Object.keys(DIAGRAMS);
ids.forEach((id) => { SCENES[id] = makeScene(id); });
SCENES["title"] = () => null;

/* ---------------- helpers ---------------- */

const GROUP_COLORS = ["#2F5F6B", "#C0492F", "#2ca02c", "#777777", "#B87A0A", "#2B6CB0", "#7b2cbf"];
const bridgeColorForRep = (rep: number) => {
  if (rep < 8) return TEAL;
  if (rep < 16) return CORAL;
  if (rep < 24) return "#2ca02c";
  return "#777777";
};

function convexHull(pts: { x: number; y: number }[]) {
  if (pts.length < 3) return pts.slice();
  const p = pts.slice().sort((a, b) => a.x - b.x || a.y - b.y);
  const cross = (o: any, a: any, b: any) => (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x);
  const lower: any[] = [];
  for (const pt of p) {
    while (lower.length >= 2 && cross(lower[lower.length - 2], lower[lower.length - 1], pt) <= 0) lower.pop();
    lower.push(pt);
  }
  const upper: any[] = [];
  for (const pt of p.slice().reverse()) {
    while (upper.length >= 2 && cross(upper[upper.length - 2], upper[upper.length - 1], pt) <= 0) upper.pop();
    upper.push(pt);
  }
  return lower.concat(upper.slice(1, -1));
}

function stageIndex(local: number, duration: number, nStages: number, intro = 0.5) {
  const t0 = Math.max(0, local - intro);
  const segDur = Math.max(0.1, (duration - intro - 0.4) / nStages);
  let idx = Math.floor(t0 / segDur);
  if (idx < 0) idx = 0;
  if (idx > nStages - 1) idx = nStages - 1;
  const segLocal = t0 - idx * segDur;
  const fade = smooth(clamp01(segLocal / 0.35));
  return { idx, fade };
}

/* ---------------- Bridge scene ---------------- */

const BridgeScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const stages = BD.stages as number[];
  const nStages = stages.length;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);
  const fade = 1;

  const box = { x: 0, y: 0, w: 0, h: 0 };
  // three panels
  const panelW = 560;
  const panelH = 620;
  const gap = 40;
  const totalW = panelW * 3 + gap * 2;
  const startX = (W - totalW) / 2;
  const topY = CONTENT_TOP + 10;

  const methods = ["single", "complete", "average"];
  const titles = ["Single linkage", "Complete linkage", "Group average"];

  return (
    <g>
      {methods.map((method, mi) => {
        const px = startX + mi * (panelW + gap);
        const py = topY;
        const plot = makePlot({ x: px + 20, y: py + 40, w: panelW - 40, h: panelH - 80 }, { xmin: -5, xmax: 5, ymin: -1.2, ymax: 6.2 });
        const labels = BD.methods[method].labels[stageIdx] as number[];
        // cluster rep map
        const repMap: Record<number, number> = {};
        labels.forEach((lab, pi) => {
          if (repMap[lab] === undefined || pi < repMap[lab]) repMap[lab] = pi;
        });
        // group points by cluster
        const clusters: Record<number, number[]> = {};
        labels.forEach((lab, pi) => {
          if (!clusters[lab]) clusters[lab] = [];
          clusters[lab].push(pi);
        });
        const mergesDone = stages[stageIdx];
        const remaining = BD.points.length - mergesDone;
        return (
          <g key={method}>
            <text x={px + panelW / 2} y={py + 26} textAnchor="middle" fontFamily={SANS} fontSize={26} fontWeight={700} fill={INK}>{titles[mi]}</text>
            <PlotPanel plot={plot} labels={true} axisNames={["x", "y"]} />
            {/* boundaries */}
            {Object.keys(clusters).map((ck) => {
              const ci = Number(ck);
              const ptsIdx = clusters[ci];
              if (ptsIdx.length < 2) return null;
              const pts = ptsIdx.map((i) => ({ x: plot.X(BD.points[i][0]), y: plot.Y(BD.points[i][1]) }));
              const rep = repMap[ci];
              const color = bridgeColorForRep(rep);
              if (ptsIdx.length === 2) {
                const x1 = pts[0].x, y1 = pts[0].y, x2 = pts[1].x, y2 = pts[1].y;
                const cx = (x1 + x2) / 2, cy = (y1 + y2) / 2;
                const dist = Math.hypot(x2 - x1, y2 - y1);
                const ang = (Math.atan2(y2 - y1, x2 - x1) * 180) / Math.PI;
                return (
                  <g key={ci} opacity={0.85}>
                    <ellipse cx={cx} cy={cy} rx={Math.max(dist / 2 + 14, 18)} ry={16} fill={color} fillOpacity={0.10} stroke={color} strokeOpacity={0.55} strokeWidth={2} transform={`rotate(${ang} ${cx} ${cy})`} />
                  </g>
                );
              }
              const h = convexHull(pts);
              const cx = h.reduce((s, p) => s + p.x, 0) / h.length;
              const cy = h.reduce((s, p) => s + p.y, 0) / h.length;
              const scaled = h.map((p) => ({ x: cx + (p.x - cx) * 1.12, y: cy + (p.y - cy) * 1.12 }));
              const d = scaled.map((p, i) => (i === 0 ? "M" : "L") + p.x + "," + p.y).join(" ") + " Z";
              return (
                <path key={ci} d={d} fill={color} fillOpacity={0.10} stroke={color} strokeOpacity={0.6} strokeWidth={2} />
              );
            })}
            {/* points */}
            {BD.points.map((pt: number[], i: number) => {
              const lab = labels[i];
              const rep = repMap[lab];
              const color = bridgeColorForRep(rep);
              return (
                <circle key={i} cx={plot.X(pt[0])} cy={plot.Y(pt[1])} r={5} fill={color} stroke={INK} strokeWidth={1.2} opacity={0.95} />
              );
            })}
            <text x={px + panelW / 2} y={py + panelH + 4} textAnchor="middle" fontFamily={MONO} fontSize={18} fill={DIM}>
              {mergesDone} merges · {remaining} clusters
            </text>
          </g>
        );
      })}
      <text x={W / 2} y={CONTENT_BOTTOM - 10} textAnchor="middle" fontFamily={SANS} fontSize={20} fill={DIM}>
        Same data and merge count in every panel; only the linkage rule differs.
      </text>
    </g>
  );
};

/* ---------------- Six obs scene ---------------- */

const SixColors = [TEAL, CORAL, GOLD, BLUE, "#2ca02c", "#777777"];

const SixObsScene: React.FC<{ t: number; data: any; scene: any; index: number }> = ({ scene }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const local = frame / fps;
  const duration = scene.end - scene.start;
  const nStages = 6;
  const { idx: stageIdx } = stageIndex(local, duration, nStages, 0.5);

  const points = SD.points as number[];
  const names = SD.names as string[];
  // panel rows
  const rowH = 230;
  const topY = CONTENT_TOP + 20;
  const methods = ["single", "complete", "average"];
  const titles = ["Single linkage", "Complete linkage", "Group average"];

  const xPix = (c: number) => 180 + ((c + 1) / 17) * (W - 360);

  return (
    <g>
      {methods.map((method, mi) => {
        const baseY = topY + mi * rowH;
        const labels = SD.methods[method].labels[stageIdx] as number[];
        // cluster rep map (min point index)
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
        const height = mergeIdx >= 0 ? (SD.methods[method].heights[stageIdx] as number) : 0;
        const mergeInfo = mergeIdx >= 0 ? SD.methods[method].merges[mergeIdx] : null;
        const lineY = baseY + 95;
        return (
          <g key={method}>
            <text x={120} y={baseY + 30} fontFamily={SANS} fontSize={24} fontWeight={700} fill={INK}>{titles[mi]}</text>
            {/* number line */}
            <line x1={180} y1={lineY} x2={W - 180} y2={lineY} stroke={INK} strokeOpacity={0.35} strokeWidth={1.6} />
            {Array.from({ length: 17 }).map((_, i) => {
              const v = i - 1;
              if (v < 0 || v > 16) return null;
              const x = xPix(v);
              return <line key={i} x1={x} y1={lineY - 6} x2={x} y2={lineY + 6} stroke={DIM} strokeOpacity={0.5} strokeWidth={1} />;
            })}
            {[0, 3, 8, 15].map((v) => (
              <text key={v} x={xPix(v)} y={lineY + 26} textAnchor="middle" fontFamily={MONO} fontSize={16} fill={DIM}>{v}</text>
            ))}
            {/* cluster spans */}
            {Object.keys(clusters).map((ck) => {
              const ci = Number(ck);
              const idxs = clusters[ci];
              const xs = idxs.map((i) => points[i]);
              const minC = Math.min(...xs);
              const maxC = Math.max(...xs);
              const x1 = xPix(minC) - 12;
              const x2 = xPix(maxC) + 12;
              const rep = repMap[ci];
              const color = SixColors[rep % SixColors.length];
              const isNew = mergeIdx >= 0 && mergeInfo && (
                // highlight cluster that contains the newly merged points: cluster with min index equal to min of merged? heuristic: largest cluster? We'll highlight if size>1 and contains both merged endpoints? Instead highlight if cluster rep matches min of merge endpoints? Use size check.
                idxs.length === (mergeInfo[2] as number)
              );
              return (
                <rect key={ci} x={x1} y={lineY - 34} width={x2 - x1} height={68} rx={14}
                  fill={color} fillOpacity={isNew ? 0.22 : 0.12} stroke={color} strokeOpacity={isNew ? 0.9 : 0.5} strokeWidth={isNew ? 3 : 1.6} />
              );
            })}
            {/* points */}
            {points.map((c, i) => {
              const lab = labels[i];
              const rep = repMap[lab];
              const color = SixColors[rep % SixColors.length];
              return (
                <g key={i}>
                  <circle cx={xPix(c)} cy={lineY} r={9} fill={color} stroke={INK} strokeWidth={1.5} />
                  <text x={xPix(c)} y={lineY - 46} textAnchor="middle" fontFamily={SANS} fontSize={20} fontWeight={700} fill={INK}>{names[i]}</text>
                  <text x={xPix(c)} y={lineY + 46} textAnchor="middle" fontFamily={MONO} fontSize={16} fill={DIM}>{c}</text>
                </g>
              );
            })}
            {/* merge height */}
            <text x={W - 120} y={baseY + 30} textAnchor="end" fontFamily={MONO} fontSize={20} fill={CORAL} fontWeight={700}>
              {stageIdx === 0 ? "initial: 6 clusters" : `merge ${stageIdx}: height = ${height.toFixed(height < 10 ? 2 : 2)}`}
            </text>
            {stageIdx > 0 && mergeInfo ? (
              <text x={W - 120} y={baseY + 56} textAnchor="end" fontFamily={SANS} fontSize={16} fill={DIM}>
                merged clusters {mergeInfo[0]}, {mergeInfo[1]} → size {mergeInfo[2]}
              </text>
            ) : null}
          </g>
        );
      })}
    </g>
  );
};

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
      {/* number line */}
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
      {/* Z table */}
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
      {/* explanation */}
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

SCENES["bridge"] = BridgeScene;
SCENES["sixobs"] = SixObsScene;
SCENES["zmatrices"] = ZMatricesScene;