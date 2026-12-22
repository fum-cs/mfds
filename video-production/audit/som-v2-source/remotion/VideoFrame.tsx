import React from "react";
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import {
  W, H, PAPER, INK, TEAL, SANS, TITLE_Y, SUBTITLE_Y, SUB_TRAY_TOP,
  Timing, SceneInfo,
} from "./theme";
import {
  BoardGrid, Branding, SubTray, SubtitleStrip, clamp01,
} from "./lib";

export type SceneComp = React.FC<{ t: number; data: any; scene: SceneInfo }>;

const SceneHost: React.FC<{ comp: SceneComp; data: any; scene: SceneInfo; fps: number }> = ({ comp: Comp, data, scene, fps }) => {
  const frame = useCurrentFrame();
  const t = frame / fps;
  return <Comp t={t} data={data} scene={scene} />;
};

export const VideoFrame: React.FC<{ timing: Timing; data: any; sceneMap: Record<string, SceneComp> }> = ({ timing, data, sceneMap }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const total = timing.totalSeconds;

  const activeScene = timing.scenes.find((s) => t >= s.start && t < s.end) ?? timing.scenes[timing.scenes.length - 1];
  const sceneLocal = t - activeScene.start;
  const titleOpacity = activeScene.id === "title" ? 0 : clamp01(sceneLocal / 0.3);

  const activeCue = timing.cues.find((c) => t >= c.start && t < c.end);
  const cueOpacity = activeCue
    ? Math.min(1, (t - activeCue.start) / 0.12, (activeCue.end - t) / 0.12)
    : 0;

  const fadeIn = clamp01(t / 0.35);
  const fadeOut = clamp01((total - t) / 0.4);

  return (
    <AbsoluteFill style={{ backgroundColor: PAPER }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", left: 0, top: 0 }}>
        <BoardGrid />
        {timing.scenes.map((sc) => {
          const Scene = sceneMap[sc.id];
          if (!Scene) return null;
          return (
            <Sequence key={sc.id} from={sc.from} durationInFrames={Math.max(sc.to - sc.from, 1)} layout="none">
              <SceneHost comp={Scene} data={data} scene={sc} fps={fps} />
            </Sequence>
          );
        })}
        <Branding />
        {titleOpacity > 0 ? (
          <g opacity={titleOpacity}>
            <text x={W / 2} y={TITLE_Y} textAnchor="middle" fontFamily={SANS} fontSize={38} fontWeight={700} fill={INK}>
              {activeScene.slide[0]}
            </text>
            <text x={W / 2} y={SUBTITLE_Y} textAnchor="middle" fontFamily={SANS} fontSize={21} fill={TEAL}>
              {activeScene.slide[1]}
            </text>
          </g>
        ) : null}
        <SubTray />
      </svg>
      {activeCue ? <SubtitleStrip file={activeCue.file} opacity={cueOpacity} /> : null}
      <AbsoluteFill style={{ backgroundColor: PAPER, opacity: 1 - fadeIn, pointerEvents: "none" }} />
      <AbsoluteFill style={{ backgroundColor: PAPER, opacity: 1 - fadeOut, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
