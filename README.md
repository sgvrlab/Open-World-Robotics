# 실시간 안전 제약을 고려한 로봇 팔 동작 생성

작업 공간에서 주어진 경로를 따라가도록 로봇 팔의 관절 움직임을 계산하는 기술이다. 시뮬레이션에서는 장애물 유무가 다른 두 경로 추종 시나리오 `Hello`와 `Square`를 사용한다.

## 시뮬레이션 시작

번들 루트에서 [Dockerfile](07_safety_constrained_motion_planning/Dockerfile)이 있는 원천 폴더를 빌드 경로로 지정한다. 다음 명령은 컨테이너를 빌드하고 화면 표시 없이 시뮬레이션을 시작한다.

```bash
docker build --build-arg UBUNTU_MIRROR=http://mirror.kakao.com/ubuntu \
  -t starlab-07 07_safety_constrained_motion_planning
docker run --rm -it --network none -e ROS_HOSTNAME=localhost starlab-07 bash -c \
  'source /opt/ros/melodic/setup.bash && source devel/setup.bash && exec roslaunch fetch_moveit_assistant demo.launch use_rviz:=false'
```

화면 표시와 경로 추종 시나리오 실행은 [원천 실행 안내](07_safety_constrained_motion_planning/README.md)를 따른다.

## 출처 및 라이선스

[Fetch 로봇 모델 패키지](07_safety_constrained_motion_planning/src/fetch_description/package.xml)는 [크리에이티브 커먼즈 저작자표시·비영리·동일조건변경허락 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 조건을 따른다. [Fetch 경로 계획 설정 패키지](07_safety_constrained_motion_planning/src/fetch_moveit_assistant/package.xml)와 [경로 계획 코드 패키지](07_safety_constrained_motion_planning/src/torm/package.xml)에는 BSD 라이선스가 표기돼 있다.
