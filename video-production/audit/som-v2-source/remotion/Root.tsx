import React from "react";
import { Composition } from "remotion";
import { VideoFrame } from "./VideoFrame";
import { Timing } from "./theme";
import { SCENES as INTRO } from "./scenes/IntroScenes";
import { SCENES as VDATA } from "./scenes/VScenes";
import { SCENES as COLOR } from "./scenes/ColorScenes";
import { SCENES as PYTHON } from "./scenes/PythonScenes";

import timing1 from "./data/video1.json";
import timing2 from "./data/video2.json";
import timing3 from "./data/video3.json";
import timing4 from "./data/video4.json";
import data1 from "./data/intro.json";
import data2 from "./data/vdata.json";
import data3 from "./data/color.json";

const t1 = timing1 as unknown as Timing;
const t2 = timing2 as unknown as Timing;
const t3 = timing3 as unknown as Timing;
const t4 = timing4 as unknown as Timing;

const IntroComp: React.FC = () => <VideoFrame timing={t1} data={data1} sceneMap={INTRO} />;
const VComp: React.FC = () => <VideoFrame timing={t2} data={data2} sceneMap={VDATA} />;
const ColorComp: React.FC = () => <VideoFrame timing={t3} data={data3} sceneMap={COLOR} />;
const PythonComp: React.FC = () => <VideoFrame timing={t4} data={data2} sceneMap={PYTHON} />;

const calc = (timing: Timing) => ({ durationInFrames: timing.durationInFrames, fps: timing.fps });

export const Root: React.FC = () => (
  <>
    <Composition id="SomIntro" component={IntroComp} durationInFrames={t1.durationInFrames} fps={t1.fps}
      width={1920} height={1080} defaultProps={{}} calculateMetadata={() => calc(t1)} />
    <Composition id="SomVData" component={VComp} durationInFrames={t2.durationInFrames} fps={t2.fps}
      width={1920} height={1080} defaultProps={{}} calculateMetadata={() => calc(t2)} />
    <Composition id="SomColor" component={ColorComp} durationInFrames={t3.durationInFrames} fps={t3.fps}
      width={1920} height={1080} defaultProps={{}} calculateMetadata={() => calc(t3)} />
    <Composition id="SomPython" component={PythonComp} durationInFrames={t4.durationInFrames} fps={t4.fps}
      width={1920} height={1080} defaultProps={{}} calculateMetadata={() => calc(t4)} />
  </>
);
