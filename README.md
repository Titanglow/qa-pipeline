# qa-pipeline

[![Pipeline](https://github.com/Titanglow/qa-pipeline/actions/workflows/pipeline.yml/badge.svg)](https://github.com/Titanglow/qa-pipeline/actions/workflows/pipeline.yml)

SRS 문서 하나를 넣으면 **TC 생성 → Playwright 코드 생성·실행 → 실패 로그 분류 → 통합 리포트**까지 한 번에 도는 QA 파이프라인입니다. 정답을 아는 버그 5개를 심은 앱으로, LLM이 만든 테스트가 버그를 실제로 몇 개 잡는지 쟀습니다.

> 개인 포트폴리오 5호. 1호 [srs-qa-agent](https://github.com/Titanglow/srs-qa-agent), 2호 [test-failure-triage](https://github.com/Titanglow/test-failure-triage), 3호 [web-test-agent](https://github.com/Titanglow/web-test-agent)를 이 저장소에서 고치지 않고 불러다 씁니다. 회사 코드·데이터·문서는 쓰지 않습니다.

최종 정리: [발표 자료 (PPT)](docs/final/QA_Pipeline_최종발표.pptx) · [최종 보고서 (Word)](docs/final/QA_Pipeline_최종보고서.docx)

## 결과

사람이 쓴 SRS와 화면 안내만 주고, 로컬 LLM(`gemma4:12b`)이 TC와 코드를 쓰고 실패를 분류한 결과입니다.

| 테스트한 앱 | 조건 | 잡은 버그 | 버그 없는 앱에서 PASS |
|---|---|---|---|
| 도서관 | 첫 측정 | 1/5 | 8/23 (35%) |
| 도서관 | 원인을 고친 뒤 | 5/5 | 18/20 (90%) |
| **회의실 예약** | **처음 보는 앱, 아무것도 고치지 않음** | **2/5** | **16/35 (46%)** |
| 회의실 예약 | 3호를 고친 뒤 세 번 측정 | 3/5, 3/5, 3/5 | 65/98 (66%) |
| **온라인 문구점** | **처음 보는 앱, 아무것도 고치지 않고 두 번 측정** | **4/5, 3/5** | **54/73 (74%)** |
| **택배 접수** | **3호에 검사를 더한 뒤, 처음 보는 앱** | **4/5** | **37/59 (63%)** |
| **할 일 관리** | **3호에 빈칸 검사를 더한 뒤, 처음 보는 앱** | **2/5** | **42/58 (72%)** |

- **굵은 줄이 처음 보는 앱에서의 성능입니다.** 나머지는 결과를 보고 고친 뒤 같은 앱으로 다시 잰 참고용 수치입니다. 도서관 앱의 첫 측정은 파이프라인을 만드는 중에 쟀습니다.
- **잡는 버그 수는 꾸준히 오르지 않았습니다.** 3호를 고쳐 한 가지 실수를 막아도 새 앱에서는 다른 실수가 나왔습니다. 앱마다 난이도도 달라, 앱끼리 숫자를 비교해 좋아졌다거나 나빠졌다고 말할 수는 없습니다.
- 온라인 문구점의 첫 실행은 분류 중에 멈춰, 남은 분류만 나중에 마저 했습니다.

### 배운 점

1. **한 앱에서 얻은 5/5는 다른 앱으로 이어지지 않았습니다.** 같은 SRS로 고치고 다시 재면 수치는 오르지만 실력인지 알 수 없습니다. 그래서 앱을 새로 만들어 확인했습니다.
2. **LLM에게 규칙으로 부탁하는 것만으로는 부족해 코드로 검사했습니다.** Playwright를 잘못 쓴 코드를 실행 전에 잡고 고친 코드를 보여 주자, 그 실수로 실패한 TC가 없어졌습니다. "빈칸을 모두 채우라"는 프롬프트 규칙은 수용 인원 TC 15개 중 11개에서 지켜지지 않았고, 택배 접수 앱의 오신고(버그 없는 앱에서 난 FAIL) 17건 중 12건도 같은 실수였습니다. 빈칸을 코드로 검사하게 한 뒤 잰 할 일 관리 앱에서는 빈칸 때문에 실패한 TC가 없었습니다. 다만 앱이 달라 이 결과가 모두 검사 덕분인지는 알 수 없습니다.
3. **버그를 잡는 것만큼 오신고를 거르는 것이 어렵습니다.** 회의실 예약 앱을 같은 버전으로 세 번 쟀을 때 나온 오신고 20건을 2호가 모두 "결함"으로 분류했습니다. 그래서 2호가 요구사항과 테스트 코드를 함께 읽고 "테스트 코드 문제"로도 분류하게 고쳤습니다. 같은 기록에서는 20건 중 13건(참고용)을, 그 뒤 처음 보는 앱 세 개에서는 37건 중 34건을 가려냈습니다. 진짜 버그를 드러낸 실패를 잘못 걸러낸 일은 네 앱 모두 없었습니다. 남는 오신고는 사람이 확인해야 합니다.

측정 과정, 놓친 버그의 원인, 고친 내용은 [측정 기록](docs/measurements.md)에 있습니다.

### Mock 모드

LLM 없이 사람이 써 둔 답으로 돌리는 모드입니다. 다섯 앱 모두 **5/5**이고, 도서관 앱은 37.3초 걸렸습니다(클라우드 컨테이너, CPU 4개). LLM 성능이 아니라 세 도구가 끊기지 않고 이어진다는 뜻입니다. GitHub Actions가 push마다 이 모드로 다섯 앱을 돌립니다. ([리포트 예시](docs/sample_report.md))

## 무엇을

```mermaid
flowchart LR
    SRS[SRS 문서] --> A["1호 srs-qa-agent<br/>TC 생성"]
    A -->|01_testcases.json| B["3호 web-test-agent<br/>Playwright 코드 생성·실행"]
    B -->|02_execution.json| C["2호 test-failure-triage<br/>실패 로그 분류"]
    C -->|03_triage.json| R["통합 리포트<br/>report.json · report.md"]
    B <-.->|테스트| APP["도서관 · 회의실 예약<br/>온라인 문구점 · 택배 접수<br/>할 일 관리 앱<br/>각각 정상 · 버그 5개"]
```

- 테스트할 앱은 다섯 개입니다. 앱마다 SRS, 화면 안내, 심은 버그가 한 벌씩 있습니다.
- 단계 사이는 정해진 [JSON 형식](docs/json-format.md)으로만 주고받습니다. 도구마다 다른 형식은 이 저장소의 어댑터가 바꿉니다.
- 한 단계가 멈추면 어디서 멈췄는지 적고 뒤 단계는 "건너뜀"으로 남깁니다. 가짜 결과로 채우지 않습니다.

## 왜

- 1·2·3호는 각각 테스트 설계, 실패 분석, 테스트 실행을 자동화하지만 결과를 사람이 옮겨 줘야 이어집니다.
- 그대로 이으면 맞지 않습니다. 1호 Mock이 만든 TC 24개는 3호가 모두 거부하고, 3호의 실패 로그 5개는 2호가 모두 "알 수 없음"으로 분류합니다. 이 틈을 메우는 것이 이 저장소의 일입니다. ([확인한 내용](docs/json-format.md#123호와-맞지-않는-곳-어댑터가-할-일))

## 실행 방법

1·2·3호가 서브모듈로 들어 있어 함께 받아야 합니다. Docker만 있으면 됩니다.

```bash
git clone --recurse-submodules https://github.com/Titanglow/qa-pipeline.git
cd qa-pipeline
docker compose up --build
```

결과는 `runs/run_날짜시간/`에 단계별 JSON과 `report.md`로 남습니다. 중간에 멈추면 종료 코드가 1입니다.

다른 앱을 테스트하려면 끝에 `--app rooms`(회의실 예약), `--app shop`(온라인 문구점), `--app parcel`(택배 접수), `--app tasks`(할 일 관리) 중 하나를 붙입니다 (`docker compose run --rm pipeline --app rooms`).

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
python -m qa_pipeline.retriage runs/run_날짜시간 --mode ollama --model gemma4:12b   # 지난 실행의 실패를 분류만 다시
pytest                    # 브라우저 없이 도는 테스트
```

### GitHub Actions

push마다 `pytest`와 다섯 앱의 Mock 모드 전체 실행을 돌립니다. 리포트는 실행 요약 화면에 보이고, 단계별 JSON까지 `qa-report` artifact로 내려받을 수 있습니다. 단계가 하나라도 실패하거나 버그 5개 중 하나라도 놓치면 빨간불이 됩니다.

## 폴더 구조

```
srs/                  입력 SRS (가상의 도서관, 회의실 예약, 온라인 문구점, 택배 접수, 할 일 관리 앱)
mock/<앱>/            Mock 모드용 TC, Playwright 코드, 버그 정답표
external/             1·2·3호 저장소 (서브모듈, 커밋 고정)
src/qa_pipeline/
├─ contracts.py       단계 사이 JSON 형식
├─ external.py        서브모듈의 1·2·3호 불러오기
├─ targets.py         테스트할 앱 목록 (SRS, 화면 안내, 버그)
├─ apps/              회의실 예약, 온라인 문구점, 택배 접수, 할 일 관리 앱 (도서관 앱은 3호에 있음)
├─ mocks.py           Mock 답을 1호·3호에 넣기
├─ adapters/          1·2·3호 형식과의 변환
├─ stages.py          단계별로 1·3·2호 실행
├─ runner.py          단계를 차례로 잇고 결과 폴더 저장
├─ retriage.py        지난 실행의 실패를 분류만 다시
└─ report.py          버그 채점, 통합 리포트
examples/             형식 예시 JSON
docs/json-format.md   형식 설명, 1·2·3호와 맞지 않는 곳
docs/measurements.md  측정 기록: 결과, 놓친 이유, 고친 내용
docs/sample_report.md Mock 모드 실행 리포트
docs/worklog.md       작업 기록 (12.26부터 날짜별)
docs/final/           최종 발표 자료(PPT)와 최종 보고서(Word)
docs/rooms_gemma4_*   회의실 예약 앱의 실제 LLM 실행 리포트 5개
docs/shop_gemma4_*    온라인 문구점 앱의 실제 LLM 실행 리포트
docs/parcel_gemma4_*  택배 접수 앱의 실제 LLM 실행 리포트
docs/tasks_gemma4_*   할 일 관리 앱의 실제 LLM 실행 리포트
tests/
Dockerfile, compose.yaml
.github/workflows/    push마다 Mock 실행
runs/                 실행 결과 (git에 올리지 않음)
```

## 진행 단계

5단계까지 모두 마쳤습니다. 날짜별 기록은 [작업 기록](docs/worklog.md)에 있습니다.

### 1단계

- [x] 폴더 구조, 단계 사이 JSON 형식
- [x] 도서관 웹앱용 SRS와 Mock 답
- [x] 어댑터와 파이프라인 실행기, 통합 리포트
- [x] `docker compose` 한 줄 실행
- [x] GitHub Actions: push마다 Mock 모드 실행, 리포트 artifact

### 2단계

- [x] 두 번째 앱(회의실 예약)과 SRS, 심은 버그 5개
- [x] 앱을 골라 실행하기 (`--app`)
- [x] 프롬프트를 고정한 채 실제 LLM으로 측정 (2/5)
- [x] 3호를 고치고 같은 버전으로 세 번 측정 (3/5, 3/5, 3/5, 참고용)

### 3단계

- [x] 2호에 "테스트 코드 문제" 분류 추가 ([PR 1](https://github.com/Titanglow/test-failure-triage/pull/1))
- [x] 세 번째 앱(온라인 문구점)과 SRS, 심은 버그 5개
- [x] 회의실 예약 앱의 지난 실패 기록을 다시 분류해 확인 (오신고 20건 중 13건을 가려냄, 참고용)
- [x] 처음 보는 온라인 문구점 앱에서 실제 LLM으로 두 번 측정 (4/5, 3/5, 오신고 12건 중 10건을 가려냄)

### 4단계

- [x] 3호가 순서를 확인하지 않는 코드와 통과할 수 없는 확인을 실행 전에 잡게 고침 ([PR 14](https://github.com/Titanglow/web-test-agent/pull/14))
- [x] 네 번째 앱(택배 접수)과 SRS, 심은 버그 5개
- [x] 새 3호를 연결하고 처음 보는 택배 접수 앱에서 실제 LLM으로 측정 (4/5, 오신고 17건 중 16건을 가려냄)

### 5단계

- [x] 다섯 번째 앱(할 일 관리)과 SRS, 심은 버그 5개
- [x] 3호가 채우지 않은 입력칸을 실행 전에 잡게 고침 ([PR 15](https://github.com/Titanglow/web-test-agent/pull/15))
- [x] 새 3호를 연결하고 처음 보는 할 일 관리 앱에서 실제 LLM으로 측정 (2/5, 빈칸 때문에 실패한 TC 없음, 오신고 8건을 모두 가려냄)
