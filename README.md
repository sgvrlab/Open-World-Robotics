# 적대적 공격 방어와 기하 기반 시공간 구조 추론

이 번들은 열린 환경에서 로봇이 이미지와 영상을 해석하는 두 기술을 다룬다.

- **적대적 공격에 강건한 방어**는 입력에 여러 종류의 교란이 가해졌을 때 이미지 분류 모델을 평가한다. [평가 코드](03_adversarial_attack_defense/test.py)
- **기하 기반 시공간 구조 추론**은 연속된 두 영상 프레임에서 픽셀별 움직임을 추정한다.

## 실행 환경

방어 코드의 [Conda 환경 설정](03_adversarial_attack_defense/environment.yml)은 Linux x86-64와 CUDA를 사용하는 구성이다. 번들 루트에서 다음 명령으로 환경을 준비한다.

```bash
conda env create -f 03_adversarial_attack_defense/environment.yml
conda activate starlab
```

기하 추론에 필요한 패키지와 입력 데이터의 준비 방법은 [기하 추론 실행 안내](04_geometric_spatiotemporal_inference/README.md)를 따른다.

## 출처 및 라이선스

이 번들에 포함된 외부 코드의 출처와 라이선스는 [구성품별 라이선스 고지](THIRD_PARTY_NOTICES.md)에 정리한다.
