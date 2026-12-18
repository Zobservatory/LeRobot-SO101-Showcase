# SO-101 | What happens when a visual target fades?

**Robotic manipulation · LeRobot · Visual diagnostics**  
机械臂视觉操作项目展示 ｜ 数据采集、标记检测与可靠性评估

I integrated arm control and camera inputs on an SO-101 leader–follower platform and worked on training configuration, parameter adjustment and inference checks. The experiments used [Hugging Face LeRobot](https://github.com/huggingface/lerobot). A chessboard provided discrete source and destination locations.

~~~mermaid
flowchart LR
  Camera[Board view] --> Overlay[Square markers]
  Wrist[Wrist view] --> Recorder[Recorded episodes]
  Overlay --> Recorder
  Leader[Leader arm] --> Follower[Follower state]
  Follower --> Recorder
  Recorder --> Labels[Task labeling]
  Labels --> Models[Policy experiments]
~~~

## Try the synthetic experiment

Run [marker_demo.py](marker_demo.py) with Python 3.10 or later. The standard library is sufficient. The program generates a red square, gray background and blue distractor in memory. Each condition uses 30 different red intensities.

~~~sh
python marker_demo.py
~~~

A candidate needs more than 450 red pixels. After correcting for the known shift, a centroid within five pixels of the expected center counts as a pass. Lowering intensity causes the absolute red threshold to reject progressively more squares.

| Synthetic condition | Passes |
|---|---:|
| Original | 30 / 30 |
| Shift 16 px | 30 / 30 |
| Gain 0.60 | 13 / 30 |
| Gain 0.50 and shift | 0 / 30 |

## Recorded observations from the original project

The base collection contains **182 episodes, 22,875 frames, four tasks at 30 Hz**. These counts describe the recording set. Relabeled subsets overlap.

A separate offline diagnostic sampled every fifth frame over five seconds of one recording. The marker was part of the digital composite. The original frame served as the positional reference for each perturbation.

| Recorded condition | Frames passing | Relative count |
|---|---:|---|
| Original | 30 / 30 | ██████████ |
| Shift 16 px | 30 / 30 | ██████████ |
| Blur σ = 4 px | 30 / 30 | ██████████ |
| Gain 0.60 | 18 / 30 | ██████ |
| Gain 0.50 and shift | 0 / 30 | — |

The synthetic example has different pixel values, so its counts differ. The recorded frames are correlated and the digital overlay dims along with the scene. Neither test measures grasp success. Separate vision regression suites passed 13 board, 20 grasp-module and 38 camera-plugin tests.

## Research direction

The project involved ACT, SmolVLA and π0 experiments. Matched task-level success rates have not been established. A next experiment would change the raw camera view before applying markers, hold out entire recording sessions and test whether disagreement between predicted actions identifies failed transfers. Report missed failures together with unnecessary pauses.

Only an independent synthetic example, project description and aggregate measurements are included. No workplace code, recorded frames, calibration files, credentials, checkpoints or upstream source trees are distributed here.
