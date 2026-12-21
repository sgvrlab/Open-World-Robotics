# 음원 위치 추적과 불확실성을 고려한 로봇 경로 생성

이 번들은 열린 환경에서 로봇이 소리가 오는 방향을 추정하고, 주변 사람의 움직임을 예측하기 어려운 상황에서 이동 경로를 계획하는 두 연구 주제를 다룬다.

- [음원 위치 추적 원천 문서](05_sound_localization/README.md)
- [불확실성을 고려한 로봇 경로 생성 원천 문서](06_uncertainty_aware_navigation/README.md)

## 공통 실행 환경

Linux x86-64의 중앙처리장치용 환경이다. 로봇 경로 생성에 사용하는 보행자 시뮬레이션 라이브러리를 빌드하려면 Git과 C++ 컴파일러가 필요하다. 번들 루트에서 아래 명령을 실행한다.

```bash
conda env create -f environment.yml
conda activate open-world-navigation-sound
python -m pip install --no-build-isolation "pyrvo2 @ git+https://github.com/sybrenstuvel/Python-RVO2.git@c2c46ba8d59556aa10faf03479293236efea154d"
```

음원 위치 추적은 원천 문서에 안내된 위치에 평가 데이터와 모델 가중치를 둔 뒤, 번들 루트에서 `python run_sound_localization.py`로 실행한다. 로봇 경로 생성은 해당 원천 문서의 실행 절차를 따른다.
