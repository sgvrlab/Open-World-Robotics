# 구성품별 라이선스 고지

아래 고지는 각 항목에서 가리키는 외부 코드에 적용된다.

| 구성품 | 번들 내 파일 | 원본 및 라이선스 |
| --- | --- | --- |
| 피처 분리 및 재보정(FSR) | [`gumbel_sigmoid.py`](03_adversarial_attack_defense/models/gumbel_sigmoid.py), [`wideresnet34_fsr.py`](03_adversarial_attack_defense/models/wideresnet34_fsr.py)의 원본 코드 | [FSR 원본](https://github.com/wkim97/FSR/tree/aa83b86a812b6da35f5b07f5c677a9fe7243862a) · [MIT 라이선스](licenses/FSR-MIT.txt) |
| RAFT 움직임 추정 | [`model/core/`](04_geometric_spatiotemporal_inference/model/core)의 RAFT 유래 코드 | [Princeton Vision and Learning Lab의 RAFT 원본](https://github.com/princeton-vl/RAFT/tree/2888e15a51fa41140771d3f498ed8023cff098d1) · [BSD 3조항 라이선스](licenses/RAFT-BSD-3-Clause.txt) |
| NVIDIA FlowNet2 | [`datasets.py`](04_geometric_spatiotemporal_inference/model/core/datasets.py)의 데이터 로딩 코드에 원본 출처가 표기돼 있다. | [FlowNet2 원본](https://github.com/NVIDIA/flownet2-pytorch/tree/bce69c881ad2b11bef1e6ce9fd0dfd45bd8a1756) · [원본 고지 및 Apache 2.0 라이선스](licenses/FlowNet2-Apache-2.0.txt) |
| 움직임 시각화 | [`benchmark_dataset/flow_viz.py`](04_geometric_spatiotemporal_inference/benchmark_dataset/flow_viz.py), [`model/core/utils/flow_viz.py`](04_geometric_spatiotemporal_inference/model/core/utils/flow_viz.py) | [Tom Runia의 OpticalFlow Visualization 원본](https://github.com/tomrunia/OpticalFlow_Visualization/tree/248d9e4bcfa623017322a86ebf5e019b3589b0da) · [MIT 라이선스](licenses/OpticalFlow_Visualization-MIT.txt) |
