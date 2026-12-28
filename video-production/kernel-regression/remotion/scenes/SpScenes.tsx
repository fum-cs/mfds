import React from "react";
import { Img, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { W, H, CONTENT_TOP, CONTENT_BOTTOM } from "../theme";
import { clamp01, smooth } from "../lib";

const DIAGRAMS: Record<string, string> = {
  motivation: "diagrams/motivation.png",
  featuremodel: "diagrams/featuremodel.png",
  dual: "diagrams/dual.png",
  kernelmatrix: "diagrams/kernelmatrix.png",
  unregularized: "diagrams/unregularized.png",
  krr: "diagrams/krr.png",
  prediction: "diagrams/prediction.png",
  experiment: "diagrams/experiment.png",
  computational: "diagrams/computational.png",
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
SCENES["title"] = () => null;
