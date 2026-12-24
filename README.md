# qa-pipeline

[![Pipeline](https://github.com/Titanglow/qa-pipeline/actions/workflows/pipeline.yml/badge.svg)](https://github.com/Titanglow/qa-pipeline/actions/workflows/pipeline.yml)

SRS 문서 하나를 넣으면 **TC 생성 → Playwright 코드 생성·실행 → 실패 로그 분류 → 통합 리포트**까지 한 번에 도는 QA 파이프라인입니다.

> 개인 포트폴리오 5호. 1호 [srs-qa-agent](https://github.com/Titanglow/srs-qa-agent), 2호 [test-failure-triage](https://github.com/Titanglow/test-failure-triage), 3호 [web-test-agent](https://github.com/Titanglow/web-test-agent)를 고치지 않고 불러다 씁니다. 회사 코드·데이터·문서는 쓰지 않습니다.

**현재 상태: 1단계 완료.** Mock 모드로 SRS부터 통합 리포트까지 한 번에 돌고, GitHub Actions에서 push마다 자동으로 실행됩니다. 실제 LLM(gemma4:12b)으로는 첫 측정에서 버그를 1/5만 잡았고, 원인을 고친 뒤 5/5를 잡았습니다. 버그 없는 앱에서 잘못 FAIL이 난 TC는 20개 중 2개입니다.

**2단계 완료.** 프롬프트를 고칠 때 보지 않은 두 번째 앱(회의실 예약)에서는 같은 모델이 버그를 **2/5**만 잡았습니다. 도서관 앱의 5/5는 다른 앱으로 이어지지 않았습니다.

## 무엇을

```mermaid
flowchart LR
    SRS[SRS 문서] --> A["1호 srs-qa-agent<br/>TC 생성"]
    A -->|01_testcases.json| B["3호 web-test-agent<br/>Playwright 코드 생성·실행"]
    B -->|02_execution.json| C["2호 test-failure-triage<br/>실패 로그 분류"]
    C -->|03_triage.json| R["통합 리포트<br/>report.json · report.md"]
    B <-.->|테스트| APP["도서관 앱 · 회의실 예약 앱<br/>각각 정상 · 버그 5개"]
```

- 테스트할 앱은 두 개입니다. 앱마다 SRS, 화면 안내, 심은 버그가 한 벌씩 있습니다.
- 단계 사이는 정해진 [JSON 형식](docs/json-format.md)으로만 주고받습니다. 도구마다 다른 형식은 이 저장소의 어댑터가 바꿉니다.
- 한 단계가 멈추면 어디서 멈췄는지 적고 뒤 단계는 "건너뜀"으로 남깁니다. 가짜 결과로 채우지 않습니다.

## 왜

- 1·2·3호는 각각 테스트 설계, 실패 분석, 테스트 실행을 자동화하지만 결과를 사람이 옮겨 줘야 이어집니다.
- 그대로 이으면 맞지 않습니다. 1호 Mock이 만든 TC 24개는 3호가 모두 거부하고, 3호의 실패 로그 5개는 2호가 모두 "알 수 없음"으로 분류합니다. 이 틈을 메우는 것이 이 저장소의 일입니다. ([확인한 내용](docs/json-format.md#123호와-맞지-않는-곳-어댑터가-할-일))

## 결과

### Mock 모드

처음부터 끝까지 한 번에 돌린 결과입니다. ([리포트 전문](docs/sample_report.md))

| 항목 | 값 |
|---|---|
| 단계별 성공 여부 | TC 생성 성공 · Playwright 실행 성공 · 실패 분류 성공 |
| 전체 소요 시간 | 37.3초 (클라우드 컨테이너, CPU 4개) · Windows PC에서는 약 74초 · GitHub Actions에서는 두 번 돌려 72초·90초, 이미지 빌드까지 약 3분 |
| **심은 버그 5개 중 리포트에 잡힌 수** | **5/5** |

| 단계 | 내용 |
|---|---|
| 1호 TC 생성 | 요구사항 7개, TC 17개 |
| 3호 Playwright 실행 | 버그 없는 앱에서 17개 모두 PASS, 버그 앱에서 6개 FAIL |
| 2호 실패 분류 | 실패 6건 모두 결함 |

- **LLM 성능이 아닙니다.** Mock 모드의 TC와 Playwright 코드는 사람이 미리 써 둔 답입니다. 이 수치는 세 도구가 끊기지 않고 이어진다는 뜻입니다. 테스트 실행과 실패 분류(규칙 기반)는 실제로 돌립니다.
- 버그는 정상 앱 PASS, 버그 앱 FAIL, "결함" 분류를 모두 만족해야 잡은 것으로 셉니다.
- 브라우저가 없는 환경에서도 돌려 봤습니다. 3호 단계에서 멈췄다고 적고 2호는 "건너뜀", 잡은 버그 수는 0이 아니라 "측정하지 못함"으로 나왔습니다.

### 실제 LLM (gemma4:12b)

집 PC(Windows)에서 같은 SRS로, 고칠 때마다 한 번씩 돌린 결과입니다. TC와 Playwright 코드, 실패 분류를 모두 LLM이 했습니다.

| 항목 | 1차 | 2차: 3호에 근거 요구사항 전달 | 3차: 1호·3호 수정 |
|---|---|---|---|
| **심은 버그 5개 중 리포트에 잡힌 수** | 1/5 | 5/5 | **5/5** |
| 1호가 만든 TC | 23개 | 20개 | 20개 |
| 버그 없는 앱에서 PASS | 8 | 14 | **18** |
| 버그 없는 앱에서 FAIL (오신고) | 1 | 6 | **2** |
| 실행 오류 · 코드 생성 실패 | 13 · 1 | 0 · 0 | 0 · 0 |
| 소요 시간 | 기록하지 않음 (다른 LLM 작업과 동시 실행) | 1,212초 | 799초 (TC 생성 36초, 실행 488초, 분류 275초) |

- **오신고 2개가 남았습니다** (FR-02-04, FR-05-03). 그중 1개는 2호도 "결함"으로 잘못 분류했습니다. 버그 없는 앱에서 PASS인 TC만 채점하므로 5/5에는 들어가지 않지만, 정답을 모르는 실제 앱이라면 사람이 걸러야 합니다. 원인은 아래에 있습니다.
- 한 번씩 잰 값입니다. 1호가 만드는 TC도 실행마다 달라 5/5가 매번 나온다고 볼 수 없고, 줄어든 오신고에도 우연이 섞였을 수 있습니다.
- 앞선 결과를 보고 고친 뒤 같은 SRS로 다시 쟀습니다. 처음 보는 SRS에서의 성능이 아닙니다.

첫 측정에서 놓친 이유는 생성된 코드와 로그에서 확인했습니다.

| 원인 | 영향 | 조치 |
|---|---|---|
| 1호가 만든 TC에 비밀번호가 없으면 3호의 LLM이 `password123` 같은 값을 지어냄. 정상 앱에서 로그인하지 못해 실행 오류가 남 | 실행 오류 13건 전부. BUG-02·04·05를 볼 TC가 모두 여기 걸림 | 어댑터가 TC의 근거 요구사항을 3호에 함께 넘기도록 고침. 2차에서 실행 오류가 0건 |
| 1호가 중복을 찾을 때 대소문자를 무시해 `Python` 검색과 `python` 검색을 같은 TC로 봄 | 대소문자 버그(BUG-03)를 볼 TC가 남지 않을 수 있음 | 1호에서 고침 ([PR 35](https://github.com/Titanglow/srs-qa-agent/pull/35)) |
| 3호가 "대출한 도서가 없는 상태"라는 사전조건을 "대출을 했다"로 읽고 코드를 거절함 | 코드 생성 실패 1건 | 3호에서 고침 ([PR 10](https://github.com/Titanglow/web-test-agent/pull/10)) |

2차에서 나온 오신고 6건도 생성된 코드와 로그에서 확인했습니다. 앱이나 연결 부분이 아니라 LLM이 쓴 테스트의 문제였습니다.

| 원인 | 건수 | TC |
|---|---|---|
| 도서를 대출한 뒤 "내 대출" 화면으로 이동하지 않고 검색 화면에서 대출 목록을 찾음 | 3 | FR-04-01, FR-05-01, FR-05-03 |
| 1호의 TC에 SRS에 없는 "반납 완료 메시지를 확인한다"가 들어갔고, 3호가 그 문구를 그대로 기대함 | 1 | FR-06-01 |
| "반납 버튼이 없어야 한다"를 확인하면서 버튼이 보이는지도 함께 확인함 | 1 | FR-06-03 |
| 비밀번호 칸에서 `*` 글자를 찾음. 화면에만 가려질 뿐 글자로는 읽을 수 없음 | 1 | NFR-01-01 |

이 실수를 막는 규칙을 3호 프롬프트에 넣었습니다 ([PR 10](https://github.com/Titanglow/web-test-agent/pull/10)). 3차에서 오신고가 2건으로 줄었습니다.

3차에 남은 2건도 LLM이 쓴 테스트의 문제였습니다.

- **FR-05-03:** 규칙을 넣었는데도 "내 대출" 화면으로 이동하지 않고 대출 목록을 찾았습니다. 2차에서 같은 실수가 3건이었습니다.
- **FR-02-04:** "검색 결과가 없습니다."를 화면 안내에 적힌 위치가 아니라 처리 결과 메시지 자리에서 찾았습니다. 2차에서는 맞게 찾았던 TC라 새 규칙의 부작용일 수도 있지만, 한 번씩만 재서 알 수 없습니다.

같은 SRS에 맞춰 계속 고치면 수치만 좋아질 수 있어 여기서 멈췄습니다.

### 처음 보는 앱: 회의실 예약

위 수치는 같은 SRS로 고치고 다시 잰 것이라, 다른 앱에서도 되는지는 알 수 없습니다. 그래서 프롬프트를 고칠 때 쓰지 않은 앱을 새로 만들었습니다. 화면, [SRS](srs/room_app_srs.md), 버그 5개가 모두 다릅니다. 1·2·3호의 프롬프트는 도서관 앱의 3차 측정 때 그대로 둡니다.

| 버그 | 내용 |
|---|---|
| BUG-01 | 회의실을 찾을 때 수용 인원이 입력한 수와 같은 회의실이 빠진다 |
| BUG-02 | 시작 시간과 종료 시간이 같은 예약을 받는다 |
| BUG-03 | 수용 인원을 넘는 예약을 받는다 |
| BUG-04 | 시작 시간이 다르면 겹치는 예약을 받는다 |
| BUG-05 | 취소한 예약이 회의실 시간을 계속 차지한다 |

- 사람이 쓴 답(Mock)으로는 5/5입니다. 버그를 하나씩만 켠 앱에서 그 버그를 노린 TC 하나씩만 FAIL이었으므로, 버그 5개는 서로 구분해서 잡을 수 있습니다.

gemma4:12b로 처음 한 번 돌린 결과입니다. 결과를 보고 고치거나 다시 돌리지 않았습니다. ([리포트 전문](docs/rooms_gemma4_first_run.md))

| 항목 | 도서관 앱 (3차) | 회의실 예약 앱 (첫 실행) |
|---|---|---|
| **심은 버그 5개 중 리포트에 잡힌 수** | 5/5 | **2/5** (BUG-01, BUG-05) |
| 1호가 만든 TC | 20개 | 35개 |
| 버그 없는 앱에서 PASS | 18/20 | **16/35** |
| 버그 없는 앱에서 FAIL (오신고) | 2 | 6 |
| 실행 오류 · 코드 생성 실패 | 0 · 0 | 12 · 1 |
| 소요 시간 | 799초 | 907초 |

놓친 버그 3개의 이유는 서로 다릅니다.

- **BUG-02:** 시작과 종료 시간이 같은 경우를 확인하는 TC를 1호가 만들지 않았습니다.
- **BUG-03:** 3호가 쓴 코드가 선택 상자를 고르는 메서드를 잘못 불러 실행 오류가 났습니다. 이 오류를 손으로 고쳐 봐도 잡히지 않았습니다. 1호의 TC에 예약 시간이 없어 시작과 종료가 모두 09:00으로 남고, 정상 앱도 다른 이유로 거부합니다. 종료 시간까지 채우면 잡힙니다.
- **BUG-04:** 1호가 SRS에 없는 14:30을 골랐습니다. 시간은 한 시간 단위라 이 TC는 실행할 수 없습니다.

버그 없는 앱에서 PASS하지 못한 19건의 원인입니다.

| 원인 | 건수 | 어느 단계 |
|---|---|---|
| 선택 상자를 고르는 메서드를 잘못 부름 (`page.select_option(...)`) | 6 | 3호 |
| 선택 상자에 없는 시간(08:00, 19:00)을 고르는 TC | 5 | 1호 |
| 참석 인원 칸에 "4명"처럼 단위까지 입력 | 3 | 1호·3호 |
| TC에 참석 인원이 없어 빈칸으로 예약 | 2 | 1호·3호 |
| 그 밖 (없는 시간 14:30, 다른 직원 대신 같은 계정으로 로그인, 잘못된 확인 코드) | 3 | 1호·3호 |

- 2호는 버그 없는 앱에서 난 실패 18건 중 12건을 "결함"으로 잘못 분류했습니다. 2호에는 "테스트 코드 문제"라는 분류가 없습니다.
- 화면 안내는 이 저장소에서 새로 썼습니다. 선택 상자 설명이 부족해 메서드 실수를 거들었을 수 있습니다.
- 한 번 잰 값입니다. 두 앱의 난이도도 같지 않아, 차이가 모두 프롬프트 탓이라고 볼 수는 없습니다.

## 실행 방법

1·2·3호가 서브모듈로 들어 있어 함께 받아야 합니다. Docker만 있으면 됩니다.

```bash
git clone --recurse-submodules https://github.com/Titanglow/qa-pipeline.git
cd qa-pipeline
docker compose up --build
```

결과는 `runs/run_날짜시간/`에 단계별 JSON과 `report.md`로 남습니다. 중간에 멈추면 종료 코드가 1입니다.

회의실 예약 앱을 테스트하려면 끝에 `--app rooms`를 붙입니다 (`docker compose run --rm pipeline --app rooms`).

다른 SRS나 Ollama를 쓸 때 (Docker에서 Ollama 연결은 아직 확인 전이고, 아래 Docker 없는 방법으로는 확인했습니다):

```bash
docker compose run --rm pipeline --mode ollama --model gemma4:12b --ollama-url http://host.docker.internal:11434
docker compose run --rm -v ./내_SRS.md:/app/my.md pipeline my.md --mode ollama --model gemma4:12b --ollama-url http://host.docker.internal:11434
```

Docker 없이 (Python 3.10 이상, Windows에서 확인):

```bash
pip install -e ".[dev]"
playwright install chromium
python -m qa_pipeline
python -m qa_pipeline --mode ollama --model gemma4:12b   # 실제 LLM
python -m qa_pipeline --app rooms --mode ollama --model gemma4:12b   # 두 번째 앱
pytest                    # 브라우저 없이 도는 테스트
```

### GitHub Actions

push마다 `pytest`와 두 앱의 Mock 모드 전체 실행을 돌립니다. 리포트는 실행 요약 화면에 보이고, 단계별 JSON까지 `qa-report` artifact로 내려받을 수 있습니다. 단계가 하나라도 실패하거나 버그 5개 중 하나라도 놓치면 빨간불이 됩니다.

## 폴더 구조

```
srs/                  입력 SRS (가상의 도서관 앱, 회의실 예약 앱)
mock/<앱>/            Mock 모드용 TC, Playwright 코드, 버그 정답표
external/             1·2·3호 저장소 (서브모듈, 커밋 고정)
src/qa_pipeline/
├─ contracts.py       단계 사이 JSON 형식
├─ external.py        서브모듈의 1·2·3호 불러오기
├─ targets.py         테스트할 앱 목록 (SRS, 화면 안내, 버그)
├─ apps/rooms/        회의실 예약 앱 (도서관 앱은 3호에 있음)
├─ mocks.py           Mock 답을 1호·3호에 넣기
├─ adapters/          1·2·3호 형식과의 변환
├─ stages.py          단계별로 1·3·2호 실행
├─ runner.py          단계를 차례로 잇고 결과 폴더 저장
└─ report.py          버그 채점, 통합 리포트
examples/             형식 예시 JSON
docs/json-format.md   형식 설명, 1·2·3호와 맞지 않는 곳
docs/sample_report.md 실제 실행 리포트
docs/rooms_gemma4_first_run.md 회의실 예약 앱의 첫 LLM 실행 리포트
tests/
Dockerfile, compose.yaml
.github/workflows/    push마다 Mock 실행
runs/                 실행 결과 (git에 올리지 않음)
```

## 1단계

- [x] 폴더 구조, 단계 사이 JSON 형식
- [x] 도서관 웹앱용 SRS와 Mock 답
- [x] 어댑터와 파이프라인 실행기, 통합 리포트
- [x] `docker compose` 한 줄 실행
- [x] GitHub Actions: push마다 Mock 모드 실행, 리포트 artifact

## 2단계

- [x] 두 번째 앱(회의실 예약)과 SRS, 심은 버그 5개
- [x] 앱을 골라 실행하기 (`--app`)
- [x] 프롬프트를 고정한 채 실제 LLM으로 측정 (2/5)
