import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM, PAPER } from "../theme";
import { clamp01, smooth } from "../lib";

const DIAGRAMS: Record<string, string> = {
  motivation: "diagrams/motivation.png",
  agglomerative: "diagrams/agglomerative.png",
  divisive: "diagrams/divisive.png",
  dendrogram: "diagrams/dendrogram.png",
  linkage: "diagrams/linkage.png",
  bridge: "diagrams/bridge.png",
  invariance: "diagrams/invariance.png",
  macnaughton: "diagrams/macnaughton.png",
  images_intro: "diagrams/images_intro.png",
  images_features: "diagrams/images_features.png",
  images_ward: "diagrams/images_ward.png",
  tumor: "diagrams/tumor.png",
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
// title scene: no diagram
SCENES["title"] = () => null;
