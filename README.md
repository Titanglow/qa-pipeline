# qa-pipeline

SRS 문서 하나를 넣으면 **TC 생성 → Playwright 코드 생성·실행 → 실패 로그 분류 → 통합 리포트**까지 한 번에 도는 QA 파이프라인입니다.

> 개인 포트폴리오 5호. 1호 [srs-qa-agent](https://github.com/Titanglow/srs-qa-agent), 2호 [test-failure-triage](https://github.com/Titanglow/test-failure-triage), 3호 [web-test-agent](https://github.com/Titanglow/web-test-agent)를 고치지 않고 불러다 씁니다. 회사 코드·데이터·문서는 쓰지 않습니다.

**현재 상태: 1단계 진행 중.** 단계 사이 JSON 형식, 도서관 웹앱용 SRS, Mock 답까지 준비했습니다. 단계를 이어서 한 번에 돌리는 실행기는 아직 없습니다.

## 무엇을

```mermaid
flowchart LR
    SRS[SRS 문서] --> A["1호 srs-qa-agent<br/>TC 생성"]
    A -->|01_testcases.json| B["3호 web-test-agent<br/>Playwright 코드 생성·실행"]
    B -->|02_execution.json| C["2호 test-failure-triage<br/>실패 로그 분류"]
    C -->|03_triage.json| R["통합 리포트<br/>report.json · report.md"]
    B <-.->|테스트| APP["도서관 웹앱<br/>정상 · 버그 5개"]
```

- 단계 사이는 정해진 [JSON 형식](docs/json-format.md)으로만 주고받습니다. 도구마다 다른 형식은 이 저장소의 어댑터가 바꿉니다.
- 한 단계가 멈추면 어디서 멈췄는지 적고 뒤 단계는 "건너뜀"으로 남깁니다. 가짜 결과로 채우지 않습니다.

## 왜

- 1·2·3호는 각각 테스트 설계, 실패 분석, 테스트 실행을 자동화하지만 결과를 사람이 옮겨 줘야 이어집니다.
- 그대로 이으면 맞지 않습니다. 1호 Mock이 만든 TC 24개는 3호가 모두 거부하고, 3호의 실패 로그 5개는 2호가 모두 "알 수 없음"으로 분류합니다. 이 틈을 메우는 것이 이 저장소의 일입니다. ([확인한 내용](docs/json-format.md#123호와-맞지-않는-곳-어댑터가-할-일))

## 결과

아직 파이프라인으로 끝까지 돌린 실행이 없습니다. 1단계가 끝나면 채웁니다.

| 항목 | 값 |
|---|---|
| 단계별 성공 여부 | - |
| 전체 소요 시간 | - |
| 심은 버그 5개 중 리포트에 잡힌 수 | - |

준비한 재료는 단계별로 따로 돌려 확인했습니다. **Mock 답은 사람이 써 둔 것이라 아래 수치는 LLM 성능이 아닙니다.**

| 확인한 것 | 결과 |
|---|---|
| 1호: SRS에서 요구사항과 TC 만들기 | 요구사항 7개, TC 17개, 경고 0건 |
| 3호: 버그 없는 앱에서 실행 | 17개 모두 PASS |
| 3호: 버그 5개를 심은 앱에서 실행 | 6개 FAIL. 버그 5개가 모두 하나 이상의 TC에 걸림 |
| 2호: FAIL 6개의 로그 분류 | 6개 모두 결함(`product_defect`) |

## 실행 방법

지금은 형식과 Mock 답 검사만 됩니다. 1·2·3호가 서브모듈로 들어 있어 함께 받아야 합니다.

```bash
git clone --recurse-submodules https://github.com/Titanglow/qa-pipeline.git
cd qa-pipeline
pip install -e ".[dev]"
pytest
```

## 폴더 구조

```
srs/                  입력 SRS (가상의 도서관 웹앱)
mock/                 Mock 모드용 TC, Playwright 코드, 버그 정답표
external/             1·2·3호 저장소 (서브모듈, 커밋 고정)
src/qa_pipeline/
├─ contracts.py       단계 사이 JSON 형식
├─ external.py        서브모듈의 1·2·3호 불러오기
├─ mocks.py           Mock 답을 1호·3호에 넣기
└─ adapters/          1·2·3호 형식과의 변환 (예정)
examples/             형식 예시 JSON
docs/json-format.md   형식 설명, 1·2·3호와 맞지 않는 곳
tests/
runs/                 실행 결과 (git에 올리지 않음)
```

## 1단계 진행

- [x] 폴더 구조, 단계 사이 JSON 형식
- [x] 도서관 웹앱용 SRS와 Mock 답
- [ ] 어댑터와 파이프라인 실행기, 통합 리포트
- [ ] `docker compose` 한 줄 실행
- [ ] GitHub Actions: push마다 Mock 모드 실행, 리포트 artifact
