import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import {
  W, H, PAPER, INK, TEAL, DIM, SANS, MONO, TITLE_Y, SUBTITLE_Y, SUB_TRAY_TOP,
  Timing, SceneInfo,
} from "./theme";
import {
  BoardGrid, Branding, SubTray, SubtitleStrip, clamp01,
} from "./lib";

export type SceneComp = React.FC<{ t: number; data: any; scene: SceneInfo; index: number }>;

const SceneHost: React.FC<{ comp: SceneComp; data: any; scene: SceneInfo; fps: number; index: number }> = ({ comp: Comp, data, scene, fps, index }) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  return <Comp t={t} data={data} scene={scene} index={index} />;
};

export const VideoFrame: React.FC<{ timing: Timing; data: any; sceneMap: Record<string, SceneComp> }> = ({ timing, data, sceneMap }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const total = timing.totalSeconds;

  const activeIndex = Math.max(0, timing.scenes.findIndex((s) => t >= s.start && t < s.end));
  const activeScene = timing.scenes[activeIndex] ?? timing.scenes[timing.scenes.length - 1];
  const sceneLocal = t - activeScene.start;
  const titleOpacity = activeScene.id === "title" ? 0 : clamp01(sceneLocal / 0.3);

  const activeCue = timing.cues.find((c) => t >= c.start && t < c.end);
  const cueOpacity = activeCue
    ? Math.min(1, (t - activeCue.start) / 0.1, (activeCue.end - t) / 0.1)
    : 0;

  const fadeIn = clamp01(t / 0.3);
  const fadeOut = clamp01((total - t) / 0.35);

  const slideNo = String(activeIndex + 1).padStart(2, "0");
  const totalNo = String(timing.scenes.length).padStart(2, "0");

  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0 }}>
        <BoardGrid />
        {timing.scenes.map((sc, idx) => {
          const Scene = sceneMap[sc.id];
          if (!Scene) return null;
          return (
            <Sequence key={sc.id} from={sc.from} durationInFrames={Math.max(sc.to - sc.from, 1)} layout="none">
              <SceneHost comp={Scene} data={data} scene={sc} fps={fps} index={idx} />
            </Sequence>
          );
        })}
        <Branding />
        {titleOpacity > 0 && activeScene.slide[0] ? (
          <g opacity={titleOpacity}>
            <text x={W / 2} y={TITLE_Y} textAnchor="middle" fontFamily={SANS} fontSize={44} fontWeight={700} fill={INK}>
              {activeScene.slide[0]}
            </text>
            <text x={W / 2} y={SUBTITLE_Y} textAnchor="middle" fontFamily={SANS} fontSize={24} fill={TEAL}>
              {activeScene.slide[1]}
            </text>
          </g>
        ) : null}
        <text x={44} y={SUB_TRAY_TOP - 18} fontFamily={MONO} fontSize={22} fontWeight={700} fill={DIM}>
          {slideNo} / {totalNo}
        </text>
        <SubTray />
      </svg>
      {activeCue ? <SubtitleStrip file={activeCue.file} opacity={cueOpacity} /> : null}
      <AbsoluteFill style={{ backgroundColor: PAPER, opacity: 1 - fadeIn, pointerEvents: "none" }} />
      <AbsoluteFill style={{ backgroundColor: PAPER, opacity: 1 - fadeOut, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
