# TEAM PENTAGON

**게임은 많아졌는데, 우리의 선택권도 넓어졌을까?**

Steam 데이터로 게임 시장의 변화와 한국 소비자의 선택 환경을 살펴보는 인터랙티브 데이터 저널리즘 웹사이트입니다. 도시를 돌아다니며 차트, 기사, AI 뉴스 영상을 차례로 만나 볼 수 있습니다.

[웹사이트 열기](https://pentagon-project-03-526679508535.asia-northeast3.run.app/) · [시연 영상 (2분 46초)](docs/assets/demo/pentagon-demo-480p.mp4?raw=true) · [팀 원본 레포](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03) · [상세 문서](README_DETAIL.md)

![사이버펑크 도시의 간판을 눌러 콘텐츠로 이동하는 메인 화면](docs/assets/screenshots/02-main-city.webp)

*메인 화면 · 2026.12.24 시연 자료*

## 한눈에 보기

| 문제 | 데이터 | 분석 | 결과 |
| --- | --- | --- | --- |
| 게임 공급이 늘면 선택권도 늘까? | 출시 후보 136,575개 (2017–2026)<br>한국 조사 표본 54개 | 장르 · 가격 · 한국어 지원 · 리뷰 | 2만원 이하이면서 한국어 메뉴가 확인된 게임 **22/54 (40.7%)** |

> 출시 후보와 조사 표본은 서로 다른 집단입니다. 22/54는 조사 표본에서 관측한 검수용 집계값이며, 전체 Steam 시장의 비율이 아닙니다. 2026년은 부분 연도입니다.

## 무엇을 볼 수 있나요?

| 공간 | 내용 |
| --- | --- |
| DATA WORLD | 연도 · 장르 · 가격 · 언어 · 리뷰를 보여 주는 차트 8종 |
| CHOICE WORLD | 예산과 한국어 조건을 바꾸며 선택 범위 비교 |
| NEWS STUDIO | 데이터로 쓴 기사 읽기 |
| NEWS CINEMA | 약 1분 분량의 AI 뉴스 영상과 대본 |
| JOURNAL ARCHIVE | 12쪽 뉴스저널 PDF |
| DATA LAB | 데이터 출처 · 방법 · 한계 확인 |

## 만드는 과정

Steam 자료 수집 → 정제 · 출처 확인 → 집계 · 시각화 → 기사 · 영상 제작 → 웹 통합 · 배포

## 팀원과 역할

| 이름 | 역할 | 담당 |
| --- | --- | --- |
| 박찬흠 | Team Leader · Data | 팀 운영, 데이터 수집 · 정제 · 검증, 기사 · 저널 취합 |
| 김태윤 | Analytics | 통계 분석, Power BI, 시각화 · 수치 교차 검수 |
| 김형석 | Development | 웹 설계 · 개발, 데이터 · 콘텐츠 연동, 배포 |
| 정세윤 | News Content | AI 뉴스 영상 · 콘텐츠 제작과 검수 |
| 이진욱 | News Content | AI 뉴스 영상 · 콘텐츠 제작과 검수 |

## 사용 기술

| 분야 | 도구 |
| --- | --- |
| 데이터 · 분석 | Python · CSV/JSON · Power BI |
| 화면 | HTML · CSS · JavaScript · Three.js |
| 배포 | Google Cloud Run |

## 실행하기

Python 3.12가 필요합니다. 별도 API 키나 데이터베이스는 필요하지 않습니다.

```bash
git clone https://github.com/pentagon-mbc-p3-2026/pentagon-project-03.git
cd pentagon-project-03
python -B run.py
```

브라우저에서 터미널에 표시된 주소(기본 `http://127.0.0.1:8080/`)를 엽니다. Windows에서는 `START.cmd`를 더블클릭해도 됩니다.

## 더 자세히 보기

[연구 질문](README_DETAIL.md#research) · [핵심 발견](README_DETAIL.md#findings) · [차트 8종](README_DETAIL.md#visualization) · [시스템 구조](README_DETAIL.md#architecture) · [데이터 구조](README_DETAIL.md#data-model) · [현재 상태와 한계](README_DETAIL.md#status)

## 데이터 출처·저작권

- Steam 관련 수집 · 관측 자료를 사용했습니다. 기준과 한계는 [출처 · 권리 · 보안](README_DETAIL.md#rights)에 정리했습니다.
- 원천 데이터의 재배포를 허용하는 표시가 아닙니다.
- 게임명과 이미지의 권리는 각 권리자에게 있습니다.
