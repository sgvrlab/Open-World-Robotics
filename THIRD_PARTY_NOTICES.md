# 구성품별 라이선스 고지

아래 고지는 각 항목에서 가리키는 외부 코드 및 모델에 적용된다.

| 구성품 | 번들 내 파일 | 원본 및 라이선스 |
| --- | --- | --- |
| Fetch 로봇 모델 | [`fetch_description/`](07_safety_constrained_motion_planning/src/fetch_description) | Michael Ferguson과 Melonee Wise가 작성한 [Fetch Robotics의 Fetch 모델 패키지](https://github.com/fetchrobotics/fetch_ros/tree/c10411b495c93fd60a85bc0d708ecedc62493047/fetch_description) · [저작자표시·비영리·동일조건변경허락 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). 이 번들의 패키지 정보와 일부 메시 파일은 원본 공개 버전과 다르다. |
| Fetch 경로 계획 설정 | [`fetch_moveit_assistant/`](07_safety_constrained_motion_planning/src/fetch_moveit_assistant) | [패키지 정보](07_safety_constrained_motion_planning/src/fetch_moveit_assistant/package.xml)에 작성자와 BSD 라이선스가 표기돼 있다. |
| 로봇 팔 궤적 최적화(TORM) | [`torm/`](07_safety_constrained_motion_planning/src/torm)의 TORM 유래 코드 | [TORM 원본](https://github.com/cheulkang/TORM/tree/c19690af549eb362c3d2359c757a6dcc89ec65e7)과 [패키지 정보](07_safety_constrained_motion_planning/src/torm/package.xml)에 BSD 라이선스가 표기돼 있다. |
| Willow Garage 경로 계획 코드 | [`torm/`](07_safety_constrained_motion_planning/src/torm)의 [저작권 표시가 있는 코드 예시](07_safety_constrained_motion_planning/src/torm/include/torm/torm_cost.h), [`eigs`의 `torm_utils.h`](07_safety_constrained_motion_planning/src/eigs/include/eigs/torm_utils.h) | 각 파일의 Willow Garage 저작권 표시 · [BSD 3조항 라이선스](licenses/Willow-Garage-BSD-3-Clause.txt) |
