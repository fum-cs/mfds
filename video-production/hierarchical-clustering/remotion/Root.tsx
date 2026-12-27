import React from "react";
import { Composition } from "remotion";
import { VideoFrame } from "./VideoFrame";
import { Timing } from "./theme";
import { SCENES } from "./scenes/HcScenes";

import timing1 from "./data/video1.json";

const t1 = timing1 as unknown as Timing;

const Hc: React.FC = () => <VideoFrame timing={t1} data={{}} sceneMap={SCENES} />;

export const Root: React.FC = () => (
  <>
    <Composition id="HcFundamentals" component={Hc} durationInFrames={t1.durationInFrames} fps={t1.fps}
      width={1920} height={1080} defaultProps={{}} />
  </>
);
