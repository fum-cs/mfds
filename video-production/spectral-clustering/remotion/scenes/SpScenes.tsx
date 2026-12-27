import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM, PAPER } from "../theme";
import { clamp01, smooth } from "../lib";

const DIAGRAMS: Record<string, string> = {
  motivation: "diagrams/motivation.png",
  graph: "diagrams/graph.png",
  laplacian: "diagrams/laplacian.png",
  eigenvectors: "diagrams/eigenvectors.png",
  cuts: "diagrams/cuts.png",
  relaxation: "diagrams/relaxation.png",
  algorithm: "diagrams/algorithm.png",
  rings: "diagrams/rings.png",
  sensitivity: "diagrams/sensitivity.png",
  image: "diagrams/image.png",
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