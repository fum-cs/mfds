import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM, PAPER } from "../theme";
import { clamp01, smooth } from "../lib";

const DIAGRAMS: Record<string, string> = {
  motivation: "diagrams/motivation.png",
  paradigms: "diagrams/paradigms.png",
  dendrogram: "diagrams/dendrogram.png",
  linkage: "diagrams/linkage.png",
  linkage_pairs: "diagrams/linkage.png",
  bridge: "diagrams/bridge.png",
  sixobs: "diagrams/sixobs.png",
  sixobs_linkage: "diagrams/sixobs_linkage.png",
  zmatrices: "diagrams/zmatrices.png",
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
