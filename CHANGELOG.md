# Changelog

[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) 방식으로 모든 코드·문서 변경과 필요한 이유를 기록한다. 기존 기록을 보존하고 변경 없는 조회는 기록을 추가하지 않는다. 파일 변경 없는 관리 작업은 작업일지에 기록한다. 정식 Release는 별도 승인 이후 생성한다. Unreleased는 아직 릴리스되지 않은 변경이며 Commit·배포 완료를 의미하지 않는다.

## [Unreleased]

### DEV-01/02-DOC-21-R1 · PR #21 문서 병합 기록 및 이미지 경로 보완안 · 2026-12-29 KST

- 작업자 — 김형석(문서 병합 실행) · CT(ChatGPT, 사후 원격 검증 및 보완 패키지 작성 지원).
- PR #21 — [docs: update final README and add website user manual v1.2](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/21).
- PR #20 Main 기준 — `97677b588996728319364a804c90401414f5aca9`.
- PR #21 병합 Main SHA — `7c5e21afa368866205e68ee495865713aa689830`.
- 원격 비교 — PR #20 대비 PR #21 변경 파일 2개(README.md 수정, 사용자 매뉴얼 MD 추가), 1,880 additions / 461 deletions. 기타 파일 변경 0개. 문서 Commit과 Merge Commit 2개가 Main 이력에 추가됨. GitHub 등록 리뷰 0건; 오프라인 리뷰·사람 승인 여부는 별도 확인.
- 발견 사항 — 사용자 제공 12.29 GitHub 화면에서 Markdown·표 및 일부 Mermaid, 기존 Showcase 정상 표시; 신규 README 이미지 깨짐 확인. API로 대표 신규 경로 및 폴더 404 확인. 별도 매뉴얼은 루트 assets/ 참조로 신규 자산 경로 미존재.
- 목적 — README와 사용자 매뉴얼의 신규 이미지 참조를 하나의 공통 문서 자산 폴더에 통일하고, PR #21 실제 반영 기록을 정정한다.
- 신규 보완 범위 — 아래 42개 파일(3개 문서 수정 + 39개 신규 이미지). 기존 Showcase 9개와 시연 영상 및 실행 코드·데이터·GCP 설정은 변경하지 않는다.
- 이미지 원본 — 이전 v1.2 이미지 포함 ZIP(사용자 승인으로 재사용); SHA-256 `4a462846b4051a7f469e2c7de191dd75209e6c3bee70c66a09db48e8935ebf34`.
- 사전 검증 — 원격 기준 문서 Git blob SHA 3/3 일치; 원본 ZIP CRC PASS, 매뉴얼 원문은 줄바꿈 정규화 후 원격 MD와 동일; 신규 이미지 39/39 원본 바이트 일치 및 이미지 디코딩/경로 검증 PASS; README 42회(41개 고유), 매뉴얼 38회(37개 고유) 이미지 참조 중 신규 공통 자산 참조 모두 해소(패키지 기준). 기존 Showcase 9개 고유 자산의 원격 존재 확인.
- 변경 제안 — 현재 기준 Main에서 별도 문서 브랜치 `docs/manual-image-fix-20261229` 생성 후 승인된 범위만 Stage. 이번 패키지 작성 자체는 GitHub Commit/Push/PR/Merge/Cloud Run 재배포를 수행하지 않았다.
- 권리 및 승인 — 신규 32개 캡처·README 수록 자료의 외부 공개 승인 확보 보고는 기존 기록을 따른다. 주석 6개·QR 포함 공개 범위의 최종 확인, 작성자 외 팀원 리뷰 및 후속 PR 병합 승인은 대기. R18 원천 데이터 공개 및 개별 자료 재배포권과 구분.
- 남은 검증 — 후속 PR의 실제 GitHub Markdown/Mermaid/전체 이미지·링크 표시 및 통합 검수. 전체 운영 QA·실기기·발표/최종 제출 확인과 별도. 최종 Commit SHA/PR URL/병합 결과는 실제 실행 후 기록.

#### 변경 파일 (후속 보완안)

- `README.md`
- `PENTAGON_WEBSITE_USER_MANUAL_20261229_v1.2_FINAL_REVIEW.md`
- `CHANGELOG.md`
- `docs/assets/manual-review/manual_qr.png`
- `docs/assets/manual-review/shot_00.jpg`
- `docs/assets/manual-review/shot_00_annotated.jpg`
- `docs/assets/manual-review/shot_01.jpg`
- `docs/assets/manual-review/shot_02.jpg`
- `docs/assets/manual-review/shot_03.jpg`
- `docs/assets/manual-review/shot_04.jpg`
- `docs/assets/manual-review/shot_05.jpg`
- `docs/assets/manual-review/shot_06.jpg`
- `docs/assets/manual-review/shot_06_annotated.jpg`
- `docs/assets/manual-review/shot_07.jpg`
- `docs/assets/manual-review/shot_08.jpg`
- `docs/assets/manual-review/shot_09.jpg`
- `docs/assets/manual-review/shot_09_annotated.jpg`
- `docs/assets/manual-review/shot_10.jpg`
- `docs/assets/manual-review/shot_10_annotated.jpg`
- `docs/assets/manual-review/shot_11.jpg`
- `docs/assets/manual-review/shot_12.jpg`
- `docs/assets/manual-review/shot_13.jpg`
- `docs/assets/manual-review/shot_14.jpg`
- `docs/assets/manual-review/shot_15.jpg`
- `docs/assets/manual-review/shot_15_annotated.jpg`
- `docs/assets/manual-review/shot_16.jpg`
- `docs/assets/manual-review/shot_17.jpg`
- `docs/assets/manual-review/shot_18.jpg`
- `docs/assets/manual-review/shot_19.jpg`
- `docs/assets/manual-review/shot_20.jpg`
- `docs/assets/manual-review/shot_21.jpg`
- `docs/assets/manual-review/shot_22.jpg`
- `docs/assets/manual-review/shot_23.jpg`
- `docs/assets/manual-review/shot_24.jpg`
- `docs/assets/manual-review/shot_25.jpg`
- `docs/assets/manual-review/shot_26.jpg`
- `docs/assets/manual-review/shot_27.jpg`
- `docs/assets/manual-review/shot_28.jpg`
- `docs/assets/manual-review/shot_29.jpg`
- `docs/assets/manual-review/shot_30.jpg`
- `docs/assets/manual-review/shot_31.jpg`
- `docs/assets/manual-review/shot_31_annotated.jpg`


### DEV-01-02-R5-05~07 · 최종 콘텐츠 및 HTTPS 실행판 통합 · 2026-12-28 KST

- 담당자 — 김형석 · CT / Codex 기술 지원
- 작업 브랜치 — `feat/final-deployment-20261228`
- 관련 업무 — DEV-07 / DEV-08 / DEV-12 / DEV-13
- 기존 Main 기준 — `565ce46300cd3e07da58623ee88520c3509118a5`
- R4 복구 Commit — `1c3e96155124a3ce43d7a866115419ead579413a`
- R5-04 복구 Commit — `c90a01201d9997370d5f803117e5bbcecc99b61e`
- 변경 목적 — 기존 R18 실제 데이터 연동 웹사이트에 최종 영상, 최신 기사 및 뉴스저널을 적용하고 모바일 사용성 결함과 GitHub Pages HTTPS 실행 호환성을 개선한다.

#### 변경 파일

- `CHANGELOG.md`
- `README.md`
- `backend/kingdom.py`
- `run.py`
- `frontend/kingdom-charts-2.html`
- `frontend/assets/pentagon-news-final.mp4`
- `frontend/assets/Article.html`
- `frontend/assets/Article.pdf`
- `frontend/assets/Journal.pdf`

#### R5-05 · NEWS CINEMA 최종 영상 교체

- 기존 뉴스 영상을 신규 최종 MP4로 교체.
- 기존 영상 크기 46,951,321 bytes.
- 신규 영상 크기 14,267,578 bytes.
- 영상 용량 약 69.6% 감소.
- 기존 영상 SHA-256 — `e98945d8dc0cb091cf5da981ac7d42c7b40736a6e269a0f34f1367be6846b105`
- 신규 영상 SHA-256 — `3b7dd2cd5150b87b8703be84fc2884e4d84d4bf893bbe15c75c670b3c156329b`
- run.py 영상 파일 크기 및 SHA-256 검증 상수 갱신.
- 기존 영상 포스터, 중앙 PLAY 버튼, 대본 및 AI 제작 안내 보호.
- 기존 GET, HEAD, HTTP Range 및 Chunk Streaming 기능 보호.
- Backend 단계별 검증 116/116 PASS.
- HTTP 검증 37/37 PASS.
- 실제 브라우저 영상 재생 확인.
- 독립 QA 영상 재생, 음향, 자막, 탐색 및 전체화면 진입·종료 PASS.

#### R5-05B · 모바일 P1 결함 해결

- MOB-R5-01 CLOSED — DATA LAB 기능 버튼과 배경음 버튼 겹침 해결.
- MOB-R5-02 CLOSED — JOURNAL ARCHIVE PDF 열람·다운로드 버튼과 배경음 버튼 겹침 해결.
- 화면 너비 768px 이하 모바일 전용 CSS 개선.
- 하단 안전 여백 66px 및 Safe Area 대응.
- 최소 터치 영역 44px 적용.
- 소형 화면 내부 스크롤 대응.
- Inline Style CSP SHA-256 갱신.
- 모바일 수정 단계에서 기존 JavaScript 및 Script CSP 보호.
- backend/kingdom.py PAGE_SHA256 갱신.
- 모바일 수정 HTML SHA-256 — `7b9b42a62e75be1952fad2ae61daeb297a59849c24648e05ad658cb5276e36d7`

#### 모바일 Backend 및 서버 응답 검증

- 기존 실행 서버에서 구버전 HTML 응답 발견.
- 로컬 최신 HTML과 HTTP 응답의 크기 및 SHA-256 불일치 확인.
- 서버 재시작 후 최신 HTML 응답 및 바이트 일치 확인.
- 모바일 수정본 HTML 크기 10,795,535 bytes.
- Style CSP 및 기존 Script CSP 검증 PASS.
- R18 데이터 및 신규 영상 기능 보호 확인.
- Backend 모바일 검증 58/58 PASS.

#### 모바일 독립 QA

- 시험 해상도 — 320px, 375px, 390px, 430px, 768px 및 PC.
- DATA LAB 기존 겹침 영역 44×29px에서 0px²로 개선.
- JOURNAL ARCHIVE PDF 열람 겹침 영역 81×20px에서 0px²로 개선.
- JOURNAL ARCHIVE 다운로드 겹침 영역 14×20px에서 0px²로 개선.
- 전체 시험 해상도에서 대상 버튼 겹침 면적 0px² 확인.
- 배경음 독립 작동 PASS.
- DATA WORLD 이동 및 도시 복귀 PASS.
- 저널 PDF 열람 및 다운로드 PASS.
- 기존 R25 PC 9/9 및 모바일 에뮬레이션 9/9 결과는 해당 검증 기준본에 귀속하여 보존.
- 모바일 실물 기기는 NOT TESTED.

#### R5-06 · R48 콘텐츠 교체 및 R49 공식 최종본 확인

- 기존 R23 기사 및 뉴스저널을 R48 공식 웹 전달본으로 교체.
- R49 공식 인계 콘텐츠와 R48 웹 콘텐츠 3개의 SHA-256 동일성 확인.
- 동일 파일로 확인되어 추가 교체 생략.
- Article.html, Article.pdf 및 Journal.pdf 최종본 반영.
- run.py 콘텐츠 파일 크기 및 SHA-256 검증값 6줄 갱신.
- 기존 모바일 수정 HTML, R18 데이터 연동 및 신규 영상 보호.
- 서버 재시작 및 실제 HTTP 응답 무결성 확인.
- 독립 무결성 검증 41/41 PASS.
- 검증값 갱신 46/46 PASS.
- HTTP 통합시험 50/50 PASS.
- R49 Backend 단계별 검증 합계 137/137 PASS.

#### R49 콘텐츠 무결성

- Article.html — 12,044 bytes
- SHA-256 — `dcd9e3b1de9d97e5e969bff1edcd9cdf0c3d853a2e7cd96cc3377a983ff406a1`
- Article.pdf — 327,128 bytes
- SHA-256 — `a53438efa5ee58ccb33d654797c1a9932d49a6f55e58cabbbfe0dee2a7ccc785`
- Journal.pdf — 895,333 bytes
- SHA-256 — `df392f05590c33f99eb71f9c154d42db96e7bee96ec9fc065a71de3afafcc8b6`

#### R49 로컬 PC 독립 QA

- R51 기기별 검수 기준 LOCAL PC 8/8 PASS.
- 전체 표본 54개 확인.
- 2만원 이하 34개 확인.
- 두 조건 충족 22개 및 비율 40.7%, 64.7% 확인.
- 한국어 메뉴 조건 29개 확인.
- 초기화 후 54개 복귀 확인.
- 최신 기사 열람 및 자막 지원 13/22 확인.
- 기사 PDF 2페이지 열람 및 다운로드 PASS.
- 뉴스저널 PDF 12페이지 열람 및 다운로드 PASS.
- 기존 검증 결과와 중복 합산하지 않음.

#### R5-07 · GitHub Pages HTTPS 호환성 개선

- 기존 R18 데이터 Loader의 GitHub Pages HTTPS Origin 지원.
- 공식 프로젝트 Base Path `/pentagon-project-03/` 대응.
- 로컬 실행 환경 및 승인된 HTTPS 경로 처리 개선.
- 허용 주소 검증 4/4 PASS.
- 차단 주소 검증 12/12 PASS.
- 경로 해석 검증 28/28 PASS.
- Inline Script CSP SHA-256 재계산 및 갱신.
- backend/kingdom.py PAGE_SHA256 최종 갱신.
- 기존 R18 데이터, R49 콘텐츠, 모바일 수정 및 최종 영상 보호.
- Backend 최종 통합 검증 96/96 PASS.
- 로컬 HTTP 통합 검증 53/53 PASS.

#### 최종 실행판 무결성

- Frontend HTML — 10,795,879 bytes
- SHA-256 — `1d25f494d1097b51f4eda655601b63de6243d0c79de834c910fad6e460af888d`
- backend/kingdom.py SHA-256 — `c681230817c48b5ff39c4bf5fb0735637dc5b16c4f374fbf18ee4fe6c554acaa`
- run.py SHA-256 — `83bca5d67891d2cdf89ef9a30f745361deed411b2d2a444f93e8206bece793f0`
- R18 JSON SHA-256 — `1f9553114e553a2cfc40591e88272de5c466e4a0e3273ddea632438ebdf98a7b`
- connect.mjs SHA-256 — `4ce3e55b22eebd43f1f51a87ede25d4a93a8e6daace8128eaa874ea58556c052`
- review_adapter.mjs SHA-256 — `48cac41e7083f6c93394c81588d1354dc6225ea156516bf6e424c2ca9b2ffaff`
- 로컬 최종 실행 필수 자산 8개 및 Backend 파일 2개 기준 SHA-256 일치 확인.
- 기존 R4 및 R5-04 복구 Commit 보존.

#### 최종 README 및 기술 문서 갱신

- 2026-12-28 R5-07 최종 통합 실행판 기준 README 갱신.
- 기존 합성 시연판과 최신 실제 집계 데이터 실행판의 기록 구분.
- R18 데이터 연동, R49 기사 및 뉴스저널, 최종 AI 뉴스 영상 반영.
- 기존 삭제된 runtime/r6-reset-fix1 실행 경로 제거.
- Python 3.12, 루트 run.py, START.cmd 및 G3 실행 방법 정비.
- 로컬 접속 포트 8080·8081 및 Ctrl+C 종료 방법 명시.
- 최종 웹사이트 주요 기능 9개 및 실행 파일 구성 정리.
- Mermaid 기반 데이터·콘텐츠·웹사이트·배포 아키텍처 갱신.
- Frontend, Backend, HTTPS, HTTP 및 독립 QA 결과 반영.
- 모바일 P1 결함 2건 종료 및 알려진 제한사항 기록.
- 승인된 최신 main Commit 기준 Production 배포 정책 반영.
- 기존 프로젝트 소개, 팀원 정보, 시연 이미지 및 과거 검증 이력 보호.
- README 변경량 261 insertions, 58 deletions.
- README git diff --check PASS.
- README SHA-256 — `b71cbd71ce00f751231db1805e45be7515ddee0c4c347663f7212a65bdf6e13b`
- 김형석 직접 편집 및 CT / Codex 기술 문서 작성·검증 지원.

#### GitHub 인계 및 원본 보호

- PR #19 R49 인계 자료 및 R19 검수 도구 추가 파일 5개 정적 검토.
- 기존 Frontend review_adapter.mjs와 PR #19 Adapter Git Blob 동일성 확인.
- PR #19 검토 기준 기존 웹 실행 소스 변경 없음.
- R51 별도 브랜치와 PR #19를 구분하여 관리.
- R51 별도 실행 환경 자동 생성 도구 미실행.
- 기존 .gitattributes 파일별 원본 바이트 보호 규칙 유지.
- 루트 전달 ZIP, 원본 영상, 내부 검토 자료 및 예상 외 미추적 파일 등록 제외 대상으로 분류.
- 기존 개발 이력과 공개용 Commit 분리 원칙 유지.

#### PR #19 병합 및 최종 통합 사전 검증

- 2026-12-28 KST 박찬흠 팀장 R49 기술 인계 PR #19 검토 및 Main 병합 완료.
- PR #19 — feat: R49 final handoff and R19 offline review tools
- 작성자 박찬흠 · 검토 및 병합 김형석 · CT / Codex 정적 코드 검토 지원.
- 승인 리뷰 1건 및 충돌 없음 확인.
- Merge Commit — `b961a2810a3f6406f5aa354b2f4df662dd6b1f74`
- Main Tree — `53f641be73dc1fd73393004a0b36e060dbe0871d`
- handoff/heum-r49/ 기술 인계 파일 5개 등록 및 Git Blob 일치 확인.
- 기존 Frontend Adapter와 인계 Adapter 동일성 확인.
- R51 별도 브랜치 유지.
- R5-07 최종 로컬 복구 Commit — `ed06025b8392d3110c911efb665ecf814866517a`
- R5-07 최종 로컬 Tree — `df9b06aa4163cd58cb08583de326a369a08206e9`
- Remote Main 기준 등록 파일 86개 및 로컬 개발 기준 등록 파일 88개 확인.
- git merge-tree 기반 통합 시뮬레이션 PASS.
- 사전 통합 Tree — `00a537ce495c78afdd0e27aa93151fd811d06724`
- 통합 시뮬레이션 기준 전체 파일 93개, Main 대비 변경 파일 13개, 삭제 0개, 충돌 0건.
- 기존 팀원 인계 자료 및 최종 로컬 실행판의 추적 파일 보존 확인.
- 해당 Tree는 후속 문서 및 배포 Workflow 반영 전 사전 검증 결과이다.
- 최종 공개용 Commit, 원격 Main 반영 및 Production 배포는 별도 실행 결과로 기록한다.


#### Git Whitespace 검사 예외

- frontend/assets/Article.html 7행 trailing whitespace 확인.
- R48/R49 공식 전달 원본에 포함된 공백으로 보고됨.
- 공식 콘텐츠 SHA-256 보존을 위해 원본 공백 미수정.
- 해당 경고에 따른 git diff --check 미통과를 기록.
- 다른 변경 파일의 공백 검사는 별도 수행한다.

#### 공개 승인 및 알려진 제한사항

- 2026-12-28 KST 박찬흠 팀장 GitHub 등록 및 외부 배포 진행 승인 확인.
- Feature Branch Push, PR, 교차 검수, Main 통합 및 Production 배포 진행 승인.
- 김형석 최종 Main 통합 지시 및 공식 Repository 단일 작업 원칙 적용.
- 기존 PUBLIC Repository 및 URL 유지.
- Production 배포 소스는 승인된 최신 main Commit으로 제한.
- 개별 자료의 공개 이용권 및 사실 검수 조건 유지.
- R18 내부 검수 표시 및 공개 적격성 별도 확인.
- 개인정보, 인증정보, API Key 및 원본 수집 데이터 공개 제외.
- 기사 iframe 내부 인쇄 기능 제한.
- 공식 기사 원본에 R47 및 공개 승인 전 상태 문구 잔존.
- 모바일 실물 기기 NOT TESTED.
- 실제 외부 HTTPS 및 Production 환경 NOT TESTED.
- 공개 제한 자료는 별도 확인하며 필수 기능을 임의로 누락하지 않는다.

#### 담당자 및 AI 지원

- 김형석 — 개발 총괄, Frontend·Backend 통합, GitHub 관리 및 직접 실행.
- CT / Codex — 설계 검토, 코드 개발 지원, 무결성 대조, QA 분석 및 Git 통합 절차 지원.
- 단계별 검증 결과는 해당 기준본에 귀속하며 중복 합산하지 않는다.
- 실제 Commit SHA, Push, PR, Merge 및 배포 결과는 실행 이후 별도 인계 기록에 반영한다.

### DEV-01-02-R5 · 실제 데이터 및 뉴스 콘텐츠 전체 웹 통합 · 2026-12-28 KST

- 담당자 — 김형석 직접 실행 및 로컬 Commit 승인 · CT / Codex 기술 지원
- 작업 브랜치 — `feat/final-deployment-20261228`
- 관련 업무 — DEV-07-R5-01~04 / DEV-08-R5-02~04 / DEV-12-R5-04
- 기준 — PR #18 · `565ce46300cd3e07da58623ee88520c3509118a5`
- R4 복구 기준 — `1c3e96155124a3ce43d7a866115419ead579413a`
- 변경 목적 — 기존 합성 데이터 기반 웹 실행판에 실제 집계 데이터, 뉴스 기사, 뉴스저널 및 AI 뉴스 영상을 통합하고 전체 웹사이트의 로컬 실행 및 배포 준비를 지원한다.

#### 변경 파일

- `backend/kingdom.py`
- `frontend/kingdom-charts-2.html`
- `run.py`
- `frontend/assets/Article.html`
- `frontend/assets/Article.pdf`
- `frontend/assets/Journal.pdf`
- `frontend/assets/pentagon-news-final.mp4`
- `frontend/compat/connect.mjs`
- `frontend/compat/review_adapter.mjs`
- `frontend/fixtures/R18_INTERNAL_REVIEW.json`
- `CHANGELOG.md`
- `.gitattributes`

#### R5-01 · NEWS CINEMA 실제 영상 연동

- 최종 AI 뉴스 MP4 영상 연동.
- 영상 대본 및 AI 제작 안내 제공.
- 영상 재생 제어 및 배경음 관리 기능 적용.
- Frontend 검증 31/31 PASS.

#### R5-02 · Backend 영상 제공 기능

- MP4 GET 및 HEAD 요청 지원.
- HTTP Range 요청에 대한 206 및 416 응답 처리.
- 영상 파일 무결성 검증 및 Chunk Streaming 적용.
- Backend HTTP 검증 37/37 PASS.

#### R5-03 · NEWS CINEMA 사용자 경험 개선

- 실제 영상 29초 지점의 대표 장면을 포스터로 적용.
- 중앙 PLAY 버튼 및 영상 재진입 기능 적용.
- 전체화면 재생 기능 개선.
- Frontend 검증 41/41 PASS.
- Backend 단계별 검증 106/106 PASS.
- NEWS CINEMA 독립 QA PASS.

#### R5-04 · 실제 분석 데이터 및 뉴스 콘텐츠 통합

- R18 실제 집계 JSON 및 R20 데이터 Adapter 연결.
- DATA WORLD C01~C08 실제 집계 데이터 연결.
- CHOICE WORLD 실제 데이터 기반 조건 필터 적용.
- NEWS STUDIO R23 기사 HTML 및 기사 PDF 연동.
- JOURNAL ARCHIVE 최종 12페이지 뉴스저널 PDF 연동.
- DATA LAB 실제 데이터 안내 반영.
- CITIZEN VOICES 콘텐츠 수정.
- Backend 내부 검수용 승인 자산 HTTP 제공 및 파일별 무결성 검증 적용.
- Frontend 검증 75/75 PASS.
- Backend 단계별 검증 198/198 PASS.
- HTTP Integration 68/68 PASS.
- 단계별 검증 결과는 중복 가능성이 있어 단순 합산하지 않는다.

#### 무결성 검증

- Frontend SHA-256 — `48f6251a5a91a52e2ec883be263a314d4d9f61989327701ed407fe96a42ea5b4`
- Backend SHA-256 — `f28c127d3a5d6854dc039b9c708442bd53917f8b42adac5d4372d22a01bc36c3`
- run.py SHA-256 — `f6a4500e2851d4b4722ccc115b02899dedbc77c360738bce7b53931c12cdeb91`
- R18 JSON SHA-256 — `1f9553114e553a2cfc40591e88272de5c466e4a0e3273ddea632438ebdf98a7b`
- MP4 SHA-256 — `e98945d8dc0cb091cf5da981ac7d42c7b40736a6e269a0f34f1367be6846b105`
- 로컬 실행 필수 파일 10개 존재 확인 및 기준 해시 5개 일치 확인.

#### 기존 기능 및 원본 보호

- 기존 R4 복구 Commit 및 PR #18 기준 이력 유지.
- 기존 G3 실행 구조 및 합성 데이터 파일 보존.
- 기존 START.cmd 및 루트 run.py 실행 방식 유지.
- 원본 R20 및 R23 전달 ZIP은 별도 보존하며 Git 등록 대상에서 제외한다.
- 기존 GitHub Repository 주소 및 PUBLIC 상태 유지.
- Git 자동 줄바꿈 변환(CRLF/LF)으로 인한 SHA-256 불일치를 방지하기 위해 Article.html, connect.mjs 및 review_adapter.mjs에 파일별 원본 바이트 보존 규칙을 적용했다.

#### 알려진 제한사항 및 미검증 범위

- Browser Integration — PARTIAL.
- R5-ART-01 — OPEN.
- R5-CANVAS-01 — P2.
- PDF 실제 다운로드 — NOT TESTED.
- 최종 독립 통합 QA — PENDING.
- 외부 HTTPS 및 Production 환경 — NOT TESTED.
- R18 데이터 상태 — `scope=team_internal_review`, `runtime_ready=false`, `publication_approved=false`.
- 내부 검수용 데이터 및 콘텐츠의 외부 공개 승인은 별도로 관리한다.

#### 승인 및 실행 기록

- 김형석 승인 범위 — R5 전체 실행판 로컬 Git 체크포인트 확보.
- 실행 방식 — 김형석이 공식 Repository에서 VS Code 및 PowerShell을 이용하여 직접 진행.
- AI 지원 — CT / Codex 변경 범위 검토, 무결성 확인 지원, CHANGELOG 작성 및 Git 통합 절차 안내.
- GitHub Push 및 외부 공개는 박찬흠 팀장 승인 대기.
- PR 생성, Main Merge 및 실제 배포는 승인과 검증 이후 진행한다.
- 실제 Commit SHA 및 Push·PR·Merge 결과는 실행 이후 별도 인계 기록에 남긴다.


### DEV-01-02-R4 · GitHub Pages 배포 호환성 정정 · 2026-12-28 KST

- 김형석 승인 및 직접 실행 · CT / Codex 기술 지원 · `feat/final-deployment-20261228`
- 관련 업무 — DEV-07-R4 / DEV-08-R4 / DEV-12-R4
- 기준 — PR #18 · `565ce46300cd3e07da58623ee88520c3509118a5`
- 변경 파일 — `frontend/kingdom-charts-2.html`, `backend/kingdom.py`, `CHANGELOG.md`
- 변경 목적 — 기존 로컬 합성 실행판을 보호하면서 GitHub Pages HTTPS 및 프로젝트 하위 경로의 정적 호스팅 호환성을 개선했다.
- Frontend — 문서 기준 상대경로 및 Base Path 처리, GitHub Pages HTTPS Origin 지원, 허용 Entry 및 Manifest 경로 제한, Inline Script CSP SHA-256 갱신.
- Backend — 변경된 HTML에 맞게 `PAGE_SHA256` 한 줄 갱신. 기존 무결성 검증 정책 유지.
- 기존 Synthetic JSON, Manifest, Schema v2, `run.py`, `START.cmd` 및 G3 실행 구조 보존. 신규 DB·API·Dependency 추가 없음.
- 기술 소스 변경 — 2 files, +9 / -4. CHANGELOG 변경량 제외.
- Frontend Static Integrity 15/15 PASS. Backend 단계별 검증 59/59 PASS. Local HTTP 200 및 HTML 응답 바이트 일치 확인.
- 독립 QA 수용 — 2026-12-28 12:19 KST · 07_QA_TESTING_02.
- 독립 검증 — Repository 10/10 PASS, HTTP 및 내장 데이터 17/17 PASS, WORLD 진입 6/6 PASS, C01~C08 8/8 PASS, C01 표시값 10/10 MATCH, CHOICE 조건 및 초기화 6/6 PASS, G3 초기 HTTP 요청 9/9 PASS, R4 서버 재시작 PASS.
- 신규 제품 결함 0건. 기존 QA-R1-01 OPEN 유지. 기존 검증 결과와 중복 합산하지 않음.
- Frontend SHA-256 — `a179c40b56282cf88b43c60d891bc2814ebeb91588e0024370802314bc104199`
- Backend SHA-256 — `6b396bd8ae7627b29fe1c0a69c2e1cfe516a02973720f9897583505174b67c06`
- 제한사항 — 실제 외부 HTTPS 및 Production 환경 NOT TESTED. 실데이터 및 최종 미디어 미적용. G4/G5/G6/G7 HOLD 유지.
- 승인 범위 — R4 로컬 변경 기록 및 Local Commit. Push·PR·Merge·Deployment는 별도 승인 대상이다. 실제 Commit SHA 및 이후 Git 실행 결과는 별도 실행 이력에 기록한다.


### DEV-01/02-CHOICE-DIMENSIONS · 2026-12-24 KST

- 김형석 로컬 통합 요청 · 김태윤 전달본 · CT / Codex 지원 · `feat/full-synthetic-runtime-v02`
- 변경 파일 — `frontend/kingdom-charts-2.html`, `frontend/THREE-LICENSE.txt`, `backend/kingdom.py`, `README.md`, `CHANGELOG.md`
- 기존 왕국 차트를 포함하는 CHOICE DIMENSIONS를 적용했다. 로컬 통합본에서 Esc 종료 후 포인터 이탈 오류를 방지하고 CSP와 Backend 파일 해시를 갱신했다. 원본 ZIP 4개 해시 일치. 원본 HTML SHA-256 `4053a52f99ed4a6aff586924771c3502ba6edbb459bd5b98a548aa03e1481d52`.
- Chrome 모션 감소 설정에서 C01–C08 전환, 세 차원 진입 및 Esc 복귀, 도시 복귀 확인. WebGL 차단 시 큐브 대체 표시, 선택 조건 네 조합 확인. 기존 합성 v2·Manifest 유지. 모바일, 일반 모션 품질 및 실데이터 연동은 미검증.

### DEV-01/02-KINGDOM-CHARTS-2 · 2026-12-24 KST

- 김형석 요청 · CT / Codex 지원 · 로컬 작업 브랜치 `feat/full-synthetic-runtime-v02`
- 변경 파일 — `frontend/kingdom-charts-2.html`, `backend/kingdom.py`, `run.py`, `README.md`, `CHANGELOG.md`
- 루트 실행 시 KINGDOM CHARTS 2를 제공하고 내장 데이터를 합성 v2 생성값과 대조한다. G3는 `--g3`로 유지한다. RESET FIX1과 FastAPI 계약은 유지한다.
- 원본 패키지 4개 해시 확인. Chrome 모션 감소 설정에서 DATA WORLD 상단 C01–C08 전환과 도시 복귀, CHOICE WORLD 4/12건 확인. G3 경로 15개 구성과 데이터 불일치 차단 확인. 애니메이션 품질과 모바일은 미검증. 실데이터 연동과 운영 배포는 보류한다.

### DEV-01/02-FULL-SYNTHETIC-RUNTIME-INTEGRATION

- 2026-12-24 KST · 김형석 · `feat/full-synthetic-runtime-v02` · AI 지원 CT / Codex
- 목적과 변경 내용 — G3 화면과 합성 v2 생성기를 연결하고 로컬 전용 실행기 및 실행 안내를 추가했다. 응답은 메모리에서 생성하며 공개 승인 플래그는 false로 유지한다.
- MAIN CITY 썸네일과 재생 문구에 480p 시연 영상을 연결했다. 김형석 요청으로 원본을 H.264 854×480 60fps로 변환하고 오디오를 유지했다. 전체 디코딩과 로컬 경로 확인 완료. GitHub 재생은 Push 후 확인한다.
- 변경 파일 — `docs/assets/demo/pentagon-demo-480p.mp4`, `.gitattributes`, `CHANGELOG.md`, `README.md`, `START.cmd`, `backend/analytics_inspection.py`, `backend/snapshot.py`, `backend/synthetic_v2.py`, `frontend/assets/city-hub-v06.png`, `frontend/assets/pentagon.ico`, `frontend/fixtures/data_world.synthetic.json`, `frontend/fixtures/release_candidates.synthetic.json`, `frontend/index.html`, `frontend/js/chart-model.js`, `frontend/js/main.js`, `frontend/js/world-charts.js`, `frontend/js/world-loader.js`, `frontend/styles/main.css`, `run.py`, `runtime/r6-reset-fix1/CHANGELOG.md`, `runtime/r6-reset-fix1/PENTAGON_ALIGN01_R6_V2.html`, `runtime/r6-reset-fix1/SHA256SUMS`, `runtime/r6-reset-fix1/START.cmd`, `runtime/r6-reset-fix1/run.py`, `tests/frontend/browser_regression.py`, `tests/frontend/city_qa.html`, `tests/frontend/compatibility.mjs`, `tests/frontend/contract_regression.mjs`, `tests/frontend/g3-preview.mjs`, `tests/frontend/http_regression.py`, `tests/frontend/prepare_be_snapshot.py`, `tests/frontend/prepare_preview.py`, `tests/frontend/prepare_world_faults.py`, `tests/frontend/world_browser.mjs`, `tests/frontend/world_dom.mjs`, `tests/frontend/world_regression.mjs`, `tests/test_data_serving.py`, `tests/test_data_serving_v2.py`
- G3 도시 이미지·아이콘, 테스트용 합성 JSON 2개, 분석 검사 모듈과 테스트를 포함했다. R6 RESET FIX1은 별도 폴더에 배치했다.
- 검증 — G3 소스·자산 25개 해시 일치, HTTP 15개 경로 및 Node 로더 확인. R6 파일 4개 해시 및 HTTP 응답과 HTML 원본 일치. 별도 사본에서 Chrome으로 G3·R6 도시 진입, DATA WORLD 차트 메뉴 8개, 도시 복귀 및 CHOICE WORLD 4/12건(33.3%) 확인. R6는 ENTER 진입 성공, 인트로 건너뛰기 자동 클릭 시간 초과. 원격 Clone 실행은 별도 확인 대상. 원본 공백 9곳을 보존하고 R6 START.cmd의 CRLF를 유지하도록 해당 경로에만 Git 변환 예외를 적용했다.
- 승인 — 김형석의 Feature Branch Commit·Push 지시. 실데이터 연동, 운영 배포 및 병합은 제외했다.

### Added

- Task ID: DEV-01/02-README-SHOWCASE-01.
  - Author: 김형석 / CT.
  - Date / KST: 2026-12-24.
  - Branch: docs/readme-showcase-v02.
  - Purpose: 내부 시연 화면을 소개하는 README Showcase 변경안 준비 및 사용자 검토에 따른 04. User Experience 내부 배치와 팀원 이름 반영.
  - Changed Files: 준비 패키지의 README.md, CHANGELOG.md 및 원본 동일 복사 9개 (docs/assets/screenshots/01-matrix-intro.webp, docs/assets/screenshots/02-main-city.webp, docs/assets/screenshots/03-citizen-voices.webp, docs/assets/screenshots/04-data-world.webp, docs/assets/screenshots/05-choice-world.webp, docs/assets/screenshots/06-news-studio.webp, docs/assets/screenshots/07-news-cinema.webp, docs/assets/screenshots/08-journal-archive.webp, docs/assets/screenshots/09-data-lab.webp). 별도 Worktree에 적용 후 이미지 9개 SHA-256 및 README 참조 확인.
  - Changes: MATRIX INTRO, MAIN CITY, 영상 썸네일, CITIZEN VOICES, 6개 WORLD 순서 및 짧은 기능 설명. 기존 기술 문서 및 CHANGELOG 역사적 기록 보존. 03. Team & Responsibilities 이름 열 추가(박찬흠, 김태윤, 김형석, 정세윤, 이진욱), 이름 공개 승인 안내 정정. 04. User Experience 안에 Showcase를 하위 섹션으로 이동하고 개별 화면을 한 단계 낮은 제목으로 구성. 영상 원본은 패키지 및 Git 등록에서 제외.
  - Verification: main 기준 README/CHANGELOG Git blob SHA 일치, 지정 팀 구성 표·이름 공개 안내 외 기존 README 원문 복구 대조 일치, Showcase 04 하위 배치 및 10개 화면/영상 항목 확인, 이미지 9개 원본 바이트 일치, 기술 소스 작업 대상 아님. 영상 메타데이터와 9개 표본 프레임 확인(166.47초, 1920×1080, 60fps, 오디오 트랙 있음). 전체 영상·음원 공개 적격성 및 GitHub 실제 렌더링은 미확정.
  - Impact / Limitations: 화면은 내부 시연/합성 검증 자료. 팀원 이름 및 화면 9개 공개 승인, CITIZEN VOICES 상단은 로컬 루프백 주소로 확인, 영상 링크 미활성. Public Edition Runtime BLOCKED, Real Data Integration HOLD, Production Deployment HOLD.
  - Human Approval: 김형석의 Showcase 준비 승인 및 팀원 이름·배치 변경 요청 반영. 김형석이 수업용 공개 저장소의 README·CHANGELOG·화면 9개 및 Branch 생성부터 PR까지 승인. 민감정보·영상 원본·실데이터·Merge·배포 제외.
  - AI Assistance: CT — 인계 자료 확인, 미리보기 및 문서 변경안 작성, Codex가 적용 및 무결성 검증 지원.

- 2026-12-16 · V1.0 후보 수와 상세 표본의 혼동 및 구버전 JSON 재사용을 점검하기 위해 데이터 검증, 수치 검산, 임시 사본 호환성 검사와 단위 테스트를 추가했다. [검수 안내](docs/QA_GUIDE.md)

- 2026-12-14 (Final Repository Hardening): .gitattributes를 생성하여 Windows/macOS 협업의 텍스트 줄바꿈과 바이너리 처리 기준을 Repository 단위로 명시.

- 2026-12-14: frontend, backend, database, analysis, content, tests, scripts, docs, .github/workflows 및 빈 폴더용 .gitkeep 생성.
- AGENTS.md, CONTRIBUTING.md, SECURITY.md, CHANGELOG.md와 PR 템플릿 작성.
- 범용 초기 .gitignore 및 주석 기반 .env.example 작성.

### Changed

- Task ID: DEV-01/02-POST-RELEASE-DOC-01.
  - Author: 김형석.
  - Date / KST: 2026-12-24.
  - Branch: docs/post-main-release-v02.
  - Changed Files: README.md, CHANGELOG.md.
  - Purpose: PR #10·#11 병합 이후 main 소스 통합 상태와 공개 개발 기반의 실행 한계를 정확히 안내.
  - Changes: 최신 origin/develop 기준의 새 격리 Clone과 지정 로컬 Branch에서 문서 두 개만 정정. Main Source Integration COMPLETE, main 2c770020b42f07c603e9ed98f7c6340e183c7262, develop 022e7ceff841f6c1b6217a960cde8b40022673d3, 공통 Tree 258c4f96416f1f5ddd41205bc41bfb42e2a7e7d0, 승인 기술 소스 13/13 및 등록 파일 39개를 기록. 기본 Clone의 개발 기반과 별도 내부 실행판을 구분. 기존 날짜별 이력은 보존하고 12/24 마일스톤을 추가. 신규 공식 이름은 김형석(필요 시 Hyung-suk Kim)으로 표기하며 과거 DOMI 작성자·승인 이력은 대체하지 않음.
  - Verification: 실행 직전 원격 main/develop SHA와 Clone 기준 및 공통 Tree 일치 확인. GitHub PR #10/#11 merged=true 확인. 변경 범위·Diff·파일 SHA-256 및 기존 기록·기술 소스 보존을 문서 검증 대상으로 확인. 기술 QA는 반복하지 않음; 기존 Scoped Technical QA PASS 및 승인 소스 13/13 증거를 유지.
  - Limitations: Overall Integration Readiness PARTIAL, R6 Overall QA PARTIAL, Public Edition Runtime BLOCKED, Real Data Integration HOLD, Production Deployment HOLD. main 소스 통합은 완전한 내부 실행판 공개나 신규 환경·실제 브라우저·실데이터 검증 완료를 의미하지 않음.
  - Human Approval: 김형석이 새 격리 Clone·로컬 문서 Branch 생성 및 README.md·CHANGELOG.md 수정·검증을 승인. 이 항목은 문서 준비 시점의 기록이며 Stage / Commit / Push / PR 생성 / Merge / Deployment는 실행하지 않음. 후속 실행·승인 이력은 해당 작업 PR이 생성된 뒤 그 PR에서 확인.
  - AI Assistance: CODEX — 기준 확인, 문서 편집 및 Diff·무결성 검증 지원; CT — 보고 및 별도 실행 승인 검토 대상. 사람 검토 완료를 대신 주장하지 않음.

- Task ID: DEV-INTEG-DOC-01-R1.
  - Owner / Human Approval: DOMI — 2026-12-23 최종 문서 정정 및 검증 승인. Stage / Commit / Push / Merge / Deployment는 이번 작업에서 금지.
  - Executor / AI Assistance: CODEX — 승인 범위의 문서 정정 및 문서 Diff·보존·상태 검증 지원. 사람의 독립 리뷰나 Merge 승인을 대신하지 않음.
  - Date / KST: 2026-12-23.
  - Branch / Baseline HEAD: docs/develop-integration-status / 03f84f0623f8385e58fa625320c6b7bed3b18c81.
  - Actual Changed Files: README.md, CHANGELOG.md.
  - Purpose / Changes: README의 DEV-INTEG-DOC-01 미실행 문구를 기존 문서 Commit·Push 완료 및 PR #10 생성 상태로 정정하고 QA 표·Workflow·현재 상태·일정을 일치시킴. 기존 작업과 R1 로컬 정정의 실행 상태를 구분. CHANGELOG의 기존 기록은 삭제·덮어쓰기 없이 보존하고 최초 작성 시점 설명과 본 R1 이력을 추가.
  - Evidence: 로컬 Branch·HEAD 일치 및 작업 전 깨끗한 Working Tree 확인. GitHub PR #10 조회에서 Head가 기준 HEAD와 일치하고 Base develop, OPEN, merged=false임을 확인. PR 본문의 DOMI Stage·Commit·Push 완료 기록 확인. git ls-remote는 연결 오류로 실패했으며 GitHub 연결 도구로 해당 PR Head·Base를 확인.
  - Validation (2026-12-23 19:42 KST): git diff --name-only HEAD로 변경 파일 정확히 2개 확인(PASS); git diff --check PASS; 추가 블록을 제외한 CHANGELOG 전체를 HEAD 원문과 대조하여 기존 이력 보존 확인(PASS); README 상태 정보와 PR #10 실행 기록 대조(PASS); git diff --exit-code HEAD -- backend frontend tests로 승인 기술 소스 변경 0개 확인(PASS); git diff --cached --exit-code로 Stage 변경 없음 확인(PASS). 최종 파일 SHA-256은 Get-FileHash -Algorithm SHA256으로 산출하여 완료 보고에 기록. 추가 문구의 비밀정보·개인 경로·내부 링크 미포함 확인. 기술 QA 및 macOS 실행 검증은 재실행하지 않음(NOT TESTED).
  - Known Limitations / Pending (2026-12-23 문서 작성·검증 당시의 역사적 기록): R1은 로컬 문서 정정이며 Stage·Commit·Push 및 PR 변경·Merge·Deployment 미실행. DOMI 검토 대기; PR #10 독립 문서 리뷰 및 별도 Merge 승인 대기. main Release PENDING, Overall Integration Readiness PARTIAL, Public Edition Runtime BLOCKED, Real Data Integration 및 Production Deployment HOLD 유지. Backend 8개·Frontend 5개 승인 소스는 변경 대상에서 제외. 이 실행·검토 대기 기록은 이후의 현재 상태를 뜻하지 않으며 실제 실행·승인 이력은 [PR #10](https://github.com/pentagon-mbc-p3-2026/pentagon-project-03/pull/10)에서 확인.
  - 문구 보완 (2026-12-24 KST, 동일 R1 범위): DOMI 전달 CT 독립 검수 결과는 기존 파일 해시·Diff·변경 범위·이력 보존 PASS. 향후 실행 상태 불일치를 방지하도록 README의 R1 Stage·Commit·Push 미실행 및 DOMI 검토 대기 문구를 문서 정정 내용과 PR #10 실행·승인 이력 참조 안내로 변경. 위 실행 대기 기록의 역사적 시점을 명시. CODEX가 문구 보완과 문서 검증을 지원하며 신규 Task·Commit 생성 없이 처리.

> 이력 시점 안내: 아래 DEV-INTEG-DOC-01의 로컬 수정 완료·집중 재검수 대기 및 Stage / Commit / Push / PR 생성 미승인·미실행 문구는 최초 문서 작성 당시의 기록이다. 이후 기존 문서 Commit·Push 및 PR #10 생성은 완료됐으며 현재 상태는 위 DEV-INTEG-DOC-01-R1 기록으로 보완한다. 아래 원문은 당시 승인 범위와 실행 이력 보존을 위해 유지한다.

- Task ID: DEV-INTEG-DOC-01.
  - Author: 김형석(DOMI); Executor: CODEX.
  - Date / KST: 2026-12-23.
  - Branch: docs/develop-integration-status.
  - Purpose: PR #6·#8·#9 병합 후 승인 develop의 실제 파일 구조·통합 상태와 집중 QA 범위를 문서에 반영.
  - Actual Changed Files: README.md, CHANGELOG.md.
  - Changes: 승인된 독립 Clone과 로컬 문서 Branch를 develop e4e52a993658e4691bf62f20816ca367f06ba2f5 / Tree 2535e2d935d80bab5db9b98a17a50d50a207a4bb에서 생성. README 상태표·구조도·Workflow·현재 상태·일정을 정정하고 Backend 8개·Frontend 5개·Health 시험 경로, 추적 파일 39개 및 main 대비 18개 Commit 차이를 명시. 현재 존재하는 DATA/QA 문서 4개의 상대 링크를 사용. RESET FIX1 HTML·Fixture·미디어·재현 도구 전체 공개를 의미하지 않도록 Allowlist 경계 유지.
  - Validation: 실행 직전 원격 develop/main SHA 및 지정 경로·Branch 미존재, Clone 기준 Commit·Tree, PR #6/#8/#9 MERGED 및 파일 목록 확인. DOMI / BASECAMP 전달 DEV-12 Scoped Technical Integration QA PASS, Approved Source Integrity 13/13, Backend Health 4/4 PASS, Frontend Module Smoke 7/7 PASS, 검증 범위 내 신규 P0 미발견을 별도 인용하며 역사적 QA와 합산하지 않음. 이번 작업은 문서 Diff·SHA·보존 확인이며 기술 QA 재실행 없음.
  - Known Limitations: Overall Integration Readiness 및 R6 Overall QA PARTIAL. 신규 환경 설치·실제 브라우저 통합 실행·실데이터 검증 완료를 주장하지 않음. DEV-INTEG-DOC-01 로컬 수정 완료, 집중 재검수 대기. main Release PENDING; Public Edition Runtime BLOCKED; Internal Presentation Edition APPROVED / FREEZE; Real Data Integration 및 Production Deployment HOLD.
  - Human Approval: DOMI / BASECAMP #08 승인 범위는 독립 Clone·로컬 Branch 생성 및 README.md·CHANGELOG.md 수정과 검증까지. Stage / Commit / Push / PR 생성·변경 / Merge / Deployment는 미승인·미실행.
  - AI Assistance: CODEX — 승인 기준 확인, 제한된 문서 편집 및 Diff·무결성 확인. 집중 재검수 완료나 새 QA 승인을 주장하지 않음.

- 2026-12-23 KST: PR #6 독립 리뷰 요청에 따른 README 상태 문구 정정.
  - Task ID: DEV-01-PR06-REVIEW-CORRECTION-R1.
  - Author: 김형석(DOMI); 로컬 문서 편집: CODEX.
  - Date / KST: 2026-12-23.
  - Branch: docs/repository-status-refresh.
  - Purpose: Feature Branch 등록 완료와 develop/main 통합 대기를 구분하고 등록 대기 문구를 실제 GitHub 상태에 맞게 정정.
  - Actual changed files: README.md, CHANGELOG.md.
  - Changes: Backend 8개 및 Frontend 5개 Feature Branch Commit/Push COMPLETE, PR #8/#9 CREATED / APPROVED를 반영. PR #6은 REVIEW CORRECTION 및 수정본 재검수 대기. develop Merge, Integration QA, main Release는 PENDING.
  - Validation: GitHub 리뷰 원문에서 heumpc0922의 APPROVED 대상 SHA를 확인: PR #8 440a1bd5d75b1cf2cb0b5d0c88aa06ab1e6f9126, PR #9 01f5bb1668a747339733748cc55ddea0424ecbae. PR #6의 기존 Head 0234f125bee17559e3d96a3df499227d11cc70e4에 대한 CHANGES_REQUESTED 확인. README 15개 섹션·Mermaid 3개·기술 설명·실행 명령·역사적 QA 및 FAIL 기록과 기존 hard-break를 보존. 신규 기술 시험은 NOT TESTED; VS Code 직접 UI 확인은 NOT VERIFIED.
  - Known Limitations: Internal Presentation Edition APPROVED 유지. Public Edition Runtime BLOCKED, Real Data Integration HOLD, Production Deployment HOLD. PR #8/#9 승인은 source registration 및 develop 통합 준비 범위이며 Merge 승인이나 통합 QA 완료를 뜻하지 않음. 이번 수정의 Commit/Push 및 PR 본문 갱신은 미실행.
  - Human Approval: DOMI가 README.md와 Root CHANGELOG.md의 로컬 수정만 승인. Stage / Commit / Push / PR 직접 수정 / Merge는 이번 작업에서 실행하지 않음.
  - AI Assistance: CODEX — 리뷰·Head 대조, 제한된 문구 수정 및 Diff·무결성 확인; CT — 지정 Reviewer, 수정본 검수 대기.

- 2026-12-23 KST (DEV-01-GOV / DEV-01-README-INTEGRATION / DEV-08 / DEV-07 / DEV-12): 승인된 README v0.2 검토 원본의 15개 섹션과 Mermaid 도식을 유지하여 문서 Branch의 README에 통합하고, 최신 로컬 origin/develop CHANGELOG 이력과 기존 PR #6 R9B 이력을 비파괴적으로 조정.
  - Task ID: DEV-01/02-FINAL-STAGE-READINESS-R1.
  - Author: CODEX (문서 편집); Owner: DOMI; Reviewer: CT (검토 대기).
  - Date / KST: 2026-12-23.
  - Branch: docs/repository-status-refresh; 작업 HEAD 202000c1849383493f6bdd63ea3593c637d3e62d; 문서 기준 origin/develop 7265b9d2531cc1445e2fccb83d9e98a6cb3e260f.
  - Changes: DEV-01-GOV PUBLIC 정책, Release Target MAIN 및 Production Deployment HOLD를 유지. DEV-08 최종 Backend 8개(__init__, data_loader, main, requirements-dev, requirements, schema_v2, schema_validator, test_health)와 DEV-07 최종 Frontend 5개(handoff, snapshot, synthetic-v2, data-loader, world-model)의 등록 범위를 README에 명시. B01/B02/B04/B11/B12/B13/B14 및 HTML·fixture·media·QA 원본은 등록 대상에서 제외하고 보존. 파일 등록 완료를 주장하지 않음.
  - Changes: ALIGN-01 freeze와 RESET FIX1 공식 종결, Internal Presentation Edition APPROVED, Public Edition BLOCKED를 반영. build.py 단독 실행은 이전 Reset 동작이며 FIX1에는 후속 patch.py 적용이 필요함을 구분. README 09-D의 공개 Health 테스트를 내부 Backend 데이터 테스트 및 역사적 결과와 분리. 각 소스 Commit에는 해당 Branch Root CHANGELOG가 별도로 필요함을 명시.
  - Validation: Backend 8개와 Frontend 5개의 실제 SHA-256이 승인된 역사적 SHA와 13/13 일치. 원본 README SHA-256 d53662a503fc6198d44587799684837229a93127968ef6daa37f660ffd633977 확인; 15개 섹션·Mermaid 원문 및 README 상대 링크 존재 확인. 문서 Branch에 없는 QA 문서는 확인된 develop Commit 링크로 연결.
  - Validation: DEV-12 기존 RESET FIX1 독립 QA 54/54 PASS, FAIL 0을 인용. 수정 전 ALIGN-01 R4 44 PASS / 4 FAIL 기록과 FE 자체 8/8 기록을 별도로 보존. 이번 작업은 문서·해시·Diff 확인이며 앱·pytest·브라우저·재빌드·설치·서버 실행은 NOT TESTED.
  - Limitations: R6 전체 PARTIAL, Public Edition BLOCKED, 실데이터·미디어 공개 및 Production Deployment HOLD. Backend 공개 8개에는 Snapshot 생성기와 B13/B14 내부 테스트가 없으며 전체 데이터 테스트를 실행할 수 없음. 신규 Commit·Push·PR 변경·Merge·배포 없음.
  - Human Approval: DOMI의 BLOCKER RESOLUTION에 따라 기존 docs-status Worktree의 Root README.md·CHANGELOG.md 로컬 수정만 승인. Stage / Commit / Push / PR Modification / Merge는 NOT AUTHORIZED. RESET 공식 종결과 내부 시연 승인 상태는 제공된 명세에 근거하며 새 QA 승인으로 확대하지 않음.
  - AI Assistance: CODEX — 승인 원본 통합, 의존성 범위 문구 정정, 해시·문서 Diff 확인; CT — 지정 Reviewer, 이번 변경 검토 완료를 주장하지 않음.


- 2026-12-21 (DEV-01-README-REFRESH-R9B): README의 로컬 합성 FE/BE 검증 보고, 원격 기준선 및 통합 상태, v2 후보·계약 변경안·실데이터 제공/공개 보류, 팀 공동 콘텐츠 역할과 수동 리뷰 정책을 최신 인계 기준으로 갱신. 기존 기술 방향과 Mermaid 도식 및 저장소 구조를 유지. 실제 앱·데이터·배포 변경 없음.

- 2026-12-21 (DEV-01-README-REFRESH): README를 공개용 프로젝트 소개, 연구 질문, 팀 역할, Static-first Hybrid 설계, 실제 원격 폴더 구조, 데이터 흐름, 개발·검수 절차 및 현황으로 개편. 로컬 개발 상태와 원격 등록 상태를 구분.
- 2026-12-14 (DEV-01 / DEV-02 / GH-23): AGENTS.md의 초기화 전용 Branch·Commit·로컬 작성 제한을 개별 작업 명세 확인 규칙으로 교체하여 후속 개발과의 충돌을 제거. 프로젝트 목적과 기존 코드·데이터·비밀정보 보호 규칙은 유지.
- GH-23: README.md에 PR #1 develop 통합 SHA·병합 시각·이전 18개 파일 검증 기록과 전체 환경 PARTIAL 상태를 반영. DOMI 제공 승인·권한 정보와 독립 미검증 사항을 구분하여 구축 완료 범위의 오해를 방지.
- GH-23: AGENTS.md, CONTRIBUTING.md, README.md에 팀원별 작업 Branch 자율 관리, 업무 담당자의 유효한 승인, 공통 영향 변경의 별도 협의·승인을 명시. 초기 관리 작업 예외와 현재 운영을 구분하고 main/develop 직접 Push 및 Force Push 금지를 유지.
- GH-23: 세 운영 문서의 과거 QA 전용 보고·줄바꿈 제한을 지속 운영 기준으로 정리하고 Commit Description에 AI Assistance·Human Approval을 명시. CHANGELOG 기존 이력을 보존하고 이번 변경 내용과 이유를 추가하여 승인·작업 추적 기준을 유지.

- 2026-12-14 (Final Repository Hardening): README.md 구조에 .gitattributes를 추가하고 README.md, CONTRIBUTING.md, AGENTS.md에 LF/CRLF·binary·UTF-8 정책 및 무단 정규화 금지를 반영. 기존 파일의 일괄 변환 없이 정책 적용과 현재 바이트 상태를 구분하도록 보완.
- AGENTS.md의 작업 범위를 최신 승인에 맞추고 실제 Git 작성자와 AI 지원 주체를 구분하도록 명시.

- 기존 README 제목·소개를 보존하고 프로젝트 맥락, 팀·일정, 구조, 운영·데이터·보안 정책, 미구축 상태와 승인 절차를 보완.

- 2026-12-14 (DEV-02 / GH-10 ~ GH-18 최종 QA): AGENTS.md, CONTRIBUTING.md, README.md 및 PR 템플릿에 모든 Git 작업의 기록 의무, Commit 제목·상세 설명, Changes/Diff 검토, Push 전후 검증, 작업일지 및 사람 승인 기준을 추가하여 변경 추적 누락을 방지.
- DOMI 전용 Windows 경로와 팀 공통 Repository Root 기준을 구분하고 Windows/macOS WORKSPACE·UTF-8·줄바꿈·대소문자 주의사항을 보완하여 다른 팀원에게 절대 경로가 강제되지 않도록 명확화.
- main/develop 직접 Push 금지와 명시적으로 승인된 최초 브랜치 등록 등 관리 작업 예외를 문서 간 통일.
- README.md, CONTRIBUTING.md, SECURITY.md에 5명 초대 발송과 수락·권한·접근 미검증 상태를 구분하여 권한 부여 완료로 오해하지 않도록 보완.
- CHANGELOG 자체의 기록 범위·이유·분류 기준을 보완하고 기존 초기화 기록을 보존.

### Fixed

- CONTRIBUTING.md의 제목만 있는 Commit 예시를 필수 상세 설명을 작성하는 절차로 수정하여 변경 기록 의무와의 불일치를 해소.

### Removed

- 없음.

### Security

- 2026-12-21 (DEV-01-README-REFRESH-R1): AGENTS.md, CONTRIBUTING.md, SECURITY.md 및 PR 템플릿의 PUBLIC 운영 문구를 통일하고, 승인된 WORKSPACE·기존 Worktree 보호·단계별 Git 승인·개인정보 및 내부 링크 공개 방지 기준을 정정. .gitignore 및 애플리케이션 코드는 변경하지 않음.
- 2026-12-21 (DEV-01-README-REFRESH): 공개용 README에서 내부 저장 위치 및 개인 식별 정보의 직접 참조를 제외하고, 승인된 자료만 등록하는 원칙과 공개 전 검수를 명시. 기존 보안 정책은 유지.
- 2026-12-14 (Final Repository Hardening): .gitignore에 *.key, *.pem, *.p12, *.pfx, *.ppk, *.jks, *.keystore를 추가하여 기존 전용 경로 밖 비밀키·인증 컨테이너의 우발적 추가 위험을 줄임. 기존 규칙은 보존.
- SECURITY.md와 공통 운영 문서에 공개 인증서 예외의 내용·공개 권한 검토 및 DOMI 승인, 기존 추적 비밀과 모든 유출을 막을 수 없는 ignore 한계를 명시. 이전 QA의 경로 밖 확장자 제한 기록은 당시 상태의 이력으로 보존.

- SECURITY.md에 인증서·개인키의 전용 경로 보관, 경로 밖 확장자 자동 제외의 한계, 원본 이용권·공개 가능 여부 확인 및 패턴 검사와 전문 보안 감사의 차이를 명시. .gitignore와 .env.example은 변경하지 않음.

### Changed

<!-- BEGIN DEV-01-02-FINAL-STAGE-READINESS-R2-FE -->
- Task ID: DEV-01/02-FINAL-STAGE-READINESS-R2 / DEV-07 / DEV-12.
  - Author: CODEX (변경 기록 편집); Owner: DOMI; Frontend Owner: 05_FRONTEND_01.
  - Date / KST: 2026-12-23.
  - Branch: feat/web-foundation.
  - Purpose: 최종 Frontend 호환 모듈 5개 등록 범위, ALIGN-01 freeze 및 RESET FIX1 공식 종결·재현 경계를 기록.
  - Actual changed files: 이번 R2에서 수정한 파일은 Root CHANGELOG.md뿐이다. 아래 기존 소스와 동결 HTML·Fixture·미디어·QA 증거·재현 도구는 수정·이동·삭제하지 않았다.
  - Changes — 등록 예정 5개: frontend/compat/handoff.js, frontend/compat/snapshot.js, frontend/compat/synthetic-v2.js, frontend/js/data-loader.js, frontend/js/world-model.js. Stage·Commit·Push 및 develop/main 통합 완료를 의미하지 않는다.
  - Changes — ALIGN-01 / RESET FIX1: ALIGN-01 동결 이력을 보존하고 공유 Reset을 00으로 복원한 FIX1의 공식 종결을 반영한다. 첫 진입 11은 유지된다. RESET HTML SHA-256: f7071532f6c9526f2717dc13395e5444c61a49bde3cf8fe43433b71be26d363e. Internal Presentation Edition APPROVED는 제공된 내부 발표 승인 범위이며 공개 허가가 아니다.
  - Changes — 재현: 기존 build.py는 frozen ALIGN HTML과 이전 Reset 동작을 생성한다. FIX1 전체 재현에는 build.py 다음 patch.py 적용이 필요하며, 이미 검증된 frozen HTML이 있으면 patch 단계부터 가능하다. patch.py는 입력 SHA를 검사하고 별도 출력 위치에 같은 파일명으로 생성한다. 이번에 재빌드하지 않았다.
  - Changes — 제외·보존: HTML, RUN/QA ZIP, Fixture·manifest/payload, 미디어, QA 원본, build.py·patch.py 등 RESET 재현 도구는 이번 공개 등록 범위 밖이다. 5개 모듈을 완전한 R6 공개 실행판으로 표시하지 않는다.
  - Validation: 수용된 FINAL-STAGE-READINESS-R1의 Frontend 5/5 SHA MATCH를 참조한다. 기존 DEV-12 독립 RESET FIX1 집중 QA 54/54 PASS, FAIL 0을 보존한다. 수정 전 ALIGN-01 독립 R4 44 PASS / 4 FAIL 및 FE 자체 8/8 기록을 삭제하거나 독립 QA로 합산하지 않는다. Web Adapter 7/7 PASS는 Node 모의 전송 검증이며 전체 R6 실행 검증과 별개다. 이번 코드 분석·시험·서버·재빌드 없음.
  - Known Limitations: 전체 R6 PARTIAL, Public Edition BLOCKED, Production Deployment HOLD. 데이터 누락 재진입·실기기·최종 미디어·실데이터 검증은 기존 미검증 범위를 유지한다. 기존 CHANGELOG의 다른 미커밋 항목은 보존하고 이번 Stage 대상에서는 제외한다.
  - Human Approval: DOMI의 FINAL STAGE READINESS R2에 따른 이 Worktree Root CHANGELOG.md 제한 편집만 승인. Stage / Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
  - AI Assistance: CODEX — 승인 범위 변경 기록 작성 및 Diff·무결성 확인; CT — 지정 Reviewer, 이번 변경 검토 완료를 주장하지 않음.
  - Task ID: DEV-01/02-FINAL-STAGE-EXECUTION-R2 — LF NORMALIZATION RESOLUTION.
    - Author: 김형석(DOMI).
    - Date: 2026-12-23 KST.
    - Branch: feat/web-foundation.
    - Purpose: LF 정규화된 Git Index SHA-256 승인 기록. 기존 원본 SHA와 Index SHA는 별도 식별값으로 유지한다.
    - Changes / F02 frontend/compat/snapshot.js: 원본 3,001 bytes, SHA-256 d20991ee113bba3f91e2e9e6ccbf4553559100eaac466c52d65be7ef4f3fd61f; 승인 Index 3,000 bytes, SHA-256 c5250b4f6ca47b56dc7315e88d8c239bbd19719fc5e7228879459746ed74f60f.
    - Changes / F03 frontend/compat/synthetic-v2.js: 원본 8,283 bytes, SHA-256 1a3aee4065d6d74a5be9d4a613fb6aba31cd3c0317de55a538beeadbc70cb3c1; 승인 Index 8,282 bytes, SHA-256 34708f75f97194b2f1e9a33ca01e0e66471c970b9d703872c8cd7d36e0ff006b.
    - Validation: R1의 15 MATCH / 2 MISMATCH 및 중단 이력을 보존한다. 기존 검증에서 .gitattributes의 text eol=lf에 따른 CRLF→LF 변환 결과가 실제 Index 바이트와 일치함을 확인했다. DOMI가 위 두 정규화 Index SHA를 수용했다. 신규 기술 분석·시험은 실행하지 않았다.
    - Human Approval: DOMI가 정규화 Index SHA, VS Code Staged Changes 2/9/6개 및 잔여 Changes를 확인·승인했다. Documentation README의 기존 Markdown hard-break 공백 2건(12행·440행)만 허용한 예외이며 다른 whitespace 오류는 일괄 허용하지 않는다. 이번에는 Frontend CHANGELOG 승인 이력 추가와 해당 추가분의 제한적 Stage만 승인했다. Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
    - Protection: 원본 JavaScript, 기존 .gitattributes, README, Backend CHANGELOG, pins.json, 내부 RESET FIX1 동결본 및 기존 QA 결과는 변경하지 않는다. 기존 Frontend CHANGELOG staged 기록과 미승인 unstaged hunk도 보존한다.
    - Known Limitations: 내부 빌드의 고정 원본 SHA와 정규화된 Git Index SHA는 동일하지 않다. 이번 승인은 공개 소스 등록 범위에만 적용하며 완전한 공개 실행판 또는 공개 재현판 승인이 아니다. Public Edition BLOCKED; Production Deployment HOLD.
    - AI Assistance: CODEX / CT — CODEX 승인 기록 반영 및 Index 검증; CT 지정 Reviewer, 이번 기록의 독립 검토 완료를 주장하지 않음.
<!-- END DEV-01-02-FINAL-STAGE-READINESS-R2-FE -->

<!-- BEGIN DEV-01-02-FINAL-STAGE-READINESS-R2-BE -->
- Task ID: DEV-01/02-FINAL-STAGE-READINESS-R2 / DEV-08.
  - Author: CODEX (변경 기록 편집); Owner: DOMI; Backend Owner: 06_BACKEND_02.
  - Date / KST: 2026-12-23.
  - Branch: feat/backend-foundation.
  - Purpose: 최종 승인 Backend 소스 8개 등록 범위와 공개 Health 실행·시험 경계를 문서화하고 내부 데이터 검증 기록과 구분.
  - Actual changed files: 이번 R2에서 수정한 파일은 Root CHANGELOG.md뿐이다. 아래 소스는 기존 미추적 구현이며 이번에 수정하거나 Stage·Commit·Push하지 않았다.
  - Changes — 등록 예정 8개: backend/__init__.py, backend/data_loader.py, backend/main.py, backend/requirements-dev.txt, backend/requirements.txt, backend/schema_v2.py, backend/schema_validator.py, tests/test_health.py.
  - Changes — 제외·보존: B01 backend/DEV08_03_CHANGELOG.md, B02 backend/DEV08_04_R1_CHANGELOG.md, B04 backend/analytics_inspection.py, B11 backend/snapshot.py, B12 backend/synthetic_v2.py, B13 tests/test_data_serving.py, B14 tests/test_data_serving_v2.py. 실제 데이터·생성 Snapshot·Fixture·내부 QA 출력도 이번 공개 등록 범위에 포함하지 않는다.
  - Changes — 실행 범위: Health 실행은 __init__.py·main.py·requirements.txt와 설치된 의존성, Health 시험은 test_health.py·requirements-dev.txt와 pytest/httpx 환경이 필요하다. data_loader.py·schema_validator.py·schema_v2.py는 검증 소스이며 완전한 데이터 제공 API 또는 Snapshot 생성기가 아니다. B13/B14는 제외된 B04/B11/B12 등에 의존하므로 공개 8개 묶음의 테스트로 안내하지 않는다.
  - Validation: 수용된 FINAL-STAGE-READINESS-R1의 Backend 8/8 SHA MATCH를 참조한다. 기존 218 PASS는 당시 내부 합성 v1/v2 Backend 전체 시험, 29/29 PASS는 별도 후속 합성 계약 호환·오류 경로, Web Adapter 7/7 PASS는 Node 모의 전송 기반 Frontend adapter 범위다. 서로 합산하거나 공개 8개 묶음의 실행 결과로 표시하지 않는다. 이번 코드 분석·설치·서버·시험 재실행 없음.
  - Known Limitations: 등록 예정 상태이며 실제 원격 등록·통합 완료가 아니다. Public Edition BLOCKED, Production Deployment HOLD. 내부 전체 데이터 시험·R6 앱 실행·실데이터 공개는 이번 승인 범위 밖이다. 기존 CHANGELOG의 다른 미커밋 항목은 보존하고 이번 Stage 대상에서는 제외한다.
  - Human Approval: DOMI의 FINAL STAGE READINESS R2에 따른 이 Worktree Root CHANGELOG.md 제한 편집만 승인. Stage / Commit / Push / PR Modification / Merge는 NOT AUTHORIZED.
  - AI Assistance: CODEX — 승인 범위 변경 기록 작성 및 Diff·무결성 확인; CT — 지정 Reviewer, 이번 변경 검토 완료를 주장하지 않음.
<!-- END DEV-01-02-FINAL-STAGE-READINESS-R2-BE -->

### Changed

<!-- BEGIN DEV-01-02-PR08-BASE-SYNC-R1 -->
- Task: DEV-01/02 - PR #8 BASE SYNCHRONIZATION EXECUTION R1.
  - Author: CODEX (local execution); Owner: DOMI; Review: CT (pending).
  - Date: 2026-12-23 KST.
  - Purpose: Prepare Backend base synchronization while preserving the original five worktrees and uncommitted work.
  - Changes: In an independent clone, merge develop f14a00ea0ef3a14c7cc281e6a162a26a0aee76d2 into Backend 440a1bd5d75b1cf2cb0b5d0c88aa06ab1e6f9126 with --no-ff --no-commit. Import existing develop documentation and DATA/QA files; add this synchronization record only.
  - Verification: Pre-record merge Index Tree exactly matches approved Simulation Tree 2e7e266aef4a941a8e06234a9e42d5fa20984706. Reuse prior conflict-free simulation and Backend 8/8 integrity evidence; no application tests rerun. Git diff --cached --check reports three inherited README Markdown hard-break whitespace findings (lines 5, 12, 443); preserve the approved README bytes.
  - Impact: Preserve latest develop README, both CHANGELOG histories, approved Backend sources, and PR #9. Original Backend local HEAD remains unchanged.
  - Human Approval: DOMI authorized isolated clone, local uncommitted merge, this CHANGELOG edit and its staging, plus VS Code Changes / Git Diff / final Index verification. Commit, Push, PR modification and develop integration are not authorized.
  - AI Assistance: CODEX; no human review completion claimed.
  - Pending: Final Index and VS Code verification reported separately; future Commit/Push require approval and any changed PR #8 Head requires independent re-review. Public Edition BLOCKED; Production Deployment HOLD.
<!-- END DEV-01-02-PR08-BASE-SYNC-R1 -->

### Changed

<!-- BEGIN DEV-01-02-PR09-INTEGRATION-PREPARATION -->
- Task: DEV-01/02 PR #9 FRONTEND INTEGRATION PREPARATION; Owner: DOMI; Executor: CODEX.
  - Date: 2026-12-23T17:37:14.509396+09:00
  - Purpose: Prepare isolated three-way synchronization without modifying the original worktree.
  - Changes proposed: Preserve both complete CHANGELOG histories (Documentation, Backend, Frontend, DATA, QA) and append this preparation record; retain latest develop README and all approved source bytes.
  - Verification performed: git merge-tree simulation; conflict limited to root CHANGELOG; source blob SHA-256 and complete historical line preservation checked. No application QA rerun.
  - Approval boundary: Preparation only. Actual merge, Stage, Commit, Push and PR changes have NOT been executed. Prior APPROVED review targets 01f5bb1668a747339733748cc55ddea0424ecbae and does not approve a future synchronization commit.
  - Pending: DOMI approval of conflict resolution and Stage; subsequent Commit/Push remain separately gated. Public Edition BLOCKED; Production Deployment HOLD.
<!-- END DEV-01-02-PR09-INTEGRATION-PREPARATION -->
