import React from "react";
import { Composition } from "remotion";
import { VideoFrame } from "./VideoFrame";
import { Timing } from "./theme";
import { SCENES as LVQ_FUND } from "./scenes/LvqFundamentalsScenes";
import { SCENES as LVQ_PY } from "./scenes/LvqPythonScenes";

import timing1 from "./data/video1.json";
import timing2 from "./data/video2.json";
import lvqdata from "./data/lvqdata.json";

const t1 = timing1 as unknown as Timing;
const t2 = timing2 as unknown as Timing;

const LvqFund: React.FC = () => <VideoFrame timing={t1} data={lvqdata} sceneMap={LVQ_FUND} />;
const LvqPy: React.FC = () => <VideoFrame timing={t2} data={lvqdata} sceneMap={LVQ_PY} />;

export const Root: React.FC = () => (
  <>
    <Composition id="LvqFundamentals" component={LvqFund} durationInFrames={t1.durationInFrames} fps={t1.fps}
      width={1920} height={1080} defaultProps={{}} />
    <Composition id="LvqPython" component={LvqPy} durationInFrames={t2.durationInFrames} fps={t2.fps}
      width={1920} height={1080} defaultProps={{}} />
  </>
);
