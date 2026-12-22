import React from "react";
import { Composition } from "remotion";
import { VideoFrame } from "./VideoFrame";
import { Timing } from "./theme";
import { SCENES as FUND_V } from "./scenes/FundamentalVScenes";
import { SCENES as PY_V } from "./scenes/PythonVScenes";
import { SCENES as MESH } from "./scenes/MeshScenes";
import { SCENES as PY_MESH } from "./scenes/PythonMeshScenes";
import { SCENES as COLOUR } from "./scenes/ColourScenes";

import timing1 from "./data/video1.json";
import timing2 from "./data/video2.json";
import timing3 from "./data/video3.json";
import timing4 from "./data/video4.json";
import timing5 from "./data/video5.json";
import vdata from "./data/vdata.json";
import meshdata from "./data/meshdata.json";
import colordata from "./data/color.json";

const t1 = timing1 as unknown as Timing;
const t2 = timing2 as unknown as Timing;
const t3 = timing3 as unknown as Timing;
const t4 = timing4 as unknown as Timing;
const t5 = timing5 as unknown as Timing;

const FundV: React.FC = () => <VideoFrame timing={t1} data={vdata} sceneMap={FUND_V} />;
const PyV: React.FC = () => <VideoFrame timing={t2} data={vdata} sceneMap={PY_V} />;
const Mesh: React.FC = () => <VideoFrame timing={t3} data={meshdata} sceneMap={MESH} />;
const PyMesh: React.FC = () => <VideoFrame timing={t4} data={meshdata} sceneMap={PY_MESH} />;
const Colour: React.FC = () => <VideoFrame timing={t5} data={colordata} sceneMap={COLOUR} />;

export const Root: React.FC = () => (
  <>
    <Composition id="SomFundamentalsV" component={FundV} durationInFrames={t1.durationInFrames} fps={t1.fps}
      width={1920} height={1080} defaultProps={{}} />
    <Composition id="SomPythonV" component={PyV} durationInFrames={t2.durationInFrames} fps={t2.fps}
      width={1920} height={1080} defaultProps={{}} />
    <Composition id="SomMesh" component={Mesh} durationInFrames={t3.durationInFrames} fps={t3.fps}
      width={1920} height={1080} defaultProps={{}} />
    <Composition id="SomPythonMesh" component={PyMesh} durationInFrames={t4.durationInFrames} fps={t4.fps}
      width={1920} height={1080} defaultProps={{}} />
    <Composition id="SomColour" component={Colour} durationInFrames={t5.durationInFrames} fps={t5.fps}
      width={1920} height={1080} defaultProps={{}} />
  </>
);
