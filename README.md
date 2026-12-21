# 열린 환경의 이미지 검색과 시각 인식

- **높은 엔트로피 데이터 처리**는 이미지 간 유사도를 확산해 사례가 적은 범주의 관련 이미지를 찾는다. [데이터 준비와 이미지 검색 실행 안내](01_high_entropy_data_processing/README.md)
- **지속 확장형 시각 임베딩 및 인식**은 이미지 특징을 비교해 같은 사람을 찾는 평가를 다룬다. [Market-1501 사람 재식별 평가 안내](02_expandable_visual_embedding/README.md)

## 공통 실행 환경

Linux x86-64용 Conda 환경이다. 시각 인식에는 CUDA 12.8을 지원하는 NVIDIA 그래픽카드와 드라이버가 필요하다. 번들 루트에서 환경을 만든 뒤 각 원천 문서의 데이터 준비와 실행 절차를 따른다.

```bash
conda env create -f environment.yml
conda activate open-world-image-search
```
