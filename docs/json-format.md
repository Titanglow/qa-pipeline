# 단계 사이 JSON 형식 (v1.0)

형식의 원본은 [`contracts.py`](../src/qa_pipeline/contracts.py)이고, 실제 모양은 [`examples/`](../examples)에 있습니다.
기준으로 읽은 1·2·3호 커밋은 `external/` 서브모듈에 고정되어 있습니다.

## 실행 폴더

```
runs/run_20261224_130000/
├─ input/srs.md          입력 SRS 사본
├─ 01_testcases.json     1호 결과
├─ 02_generated/         3호가 만든 Playwright 코드
├─ 02_execution.json     3호 결과
├─ 03_cases/<앱>/<TC ID>/  2호에 넣은 junit.xml, console.log
├─ 03_triage.json        2호 결과
├─ report.json           통합 리포트
└─ report.md
```

## 공통 겉틀

세 단계의 파일은 겉모양이 같고 `data`만 다릅니다.

| 항목 | 뜻 |
|---|---|
| `schema_version`, `run_id`, `stage` | 형식 버전, 실행 번호, 단계 이름 |
| `status` | `ok` / `partial` / `failed` / `skipped` |
| `started_at`, `elapsed_sec` | 시작 시각, 소요 시간 |
| `tool` | 불러다 쓴 저장소, 커밋, `mock`/`ollama`, 모델 |
| `error` | `failed`일 때 이유 |
| `skipped_because` | `skipped`일 때 멈춘 단계 |
| `issues` | 단계는 끝났지만 사람이 봐야 하는 일 |
| `data` | 단계 결과 |

상태별 규칙은 코드로 막아 둡니다. 어기면 파일을 읽을 때 오류가 납니다.

| 상태 | 뜻 | `data` | 다음 단계 |
|---|---|---|---|
| `ok` | 전부 처리함. 테스트가 FAIL이어도 단계는 `ok` | 있음 | 진행 |
| `partial` | 일부 항목만 처리하지 못함 | 있음 | 진행 |
| `failed` | 쓸 결과가 하나도 없음 | 없음 | 모두 `skipped` |
| `skipped` | 앞 단계가 멈춰 실행하지 않음 | 없음 | - |

3호에서 모든 TC가 `error`나 `not_generated`면 `failed`입니다. 브라우저가 없을 때 3호는 멈추지 않고 전 TC를 "실행 오류"로 돌려주므로, 그대로 넘기면 버그 0개로 보입니다.

## 단계별 `data`

| 파일 | 내용 | 핵심 항목 |
|---|---|---|
| `01_testcases.json` | 요구사항, TC | `tc_id`, `req_ids`, `precondition`, `steps`, `expected` |
| `02_execution.json` | TC마다 정상 앱과 버그 앱 실행 결과 | `outcome`, `error_type`, `log`, `code_file`, `caused_by` |
| `03_triage.json` | 실패마다 분류 결과 | `label`, `reason`, `evidence`, `defect_report` |
| `report.json` | 테스트한 앱, 단계별 상태, 심은 버그별 발견 여부 | `app`, `stages`, `stopped_at`, `bugs` |

세 단계는 `tc_id`로 이어집니다. 실패가 없으면 `03_triage.json`은 `ok`에 빈 목록입니다.

**버그를 잡았다고 세는 조건**: 어떤 TC가 정상 앱에서 `pass`, 버그 앱에서 `fail`이고, 2호가 `product_defect`로 분류함. 셋 중 하나라도 아니면 세지 않습니다. 중간에 멈춘 실행은 0개가 아니라 `null`입니다.

그 TC가 어느 버그를 잡았는지는 `caused_by`로 정합니다. 실패한 테스트를 버그를 하나씩만 켠 앱에서 다시 돌려, 그때도 `fail`인 버그를 적습니다. TC 번호로 정답을 정해 두면 LLM이 TC를 다르게 만들었을 때 채점이 틀리기 때문입니다.

## 1·2·3호와 맞지 않는 곳, 어댑터가 할 일

실제 코드를 불러 확인한 내용입니다.

### 1호 → 01_testcases.json

| 1호 | 여기서 |
|---|---|
| CLI는 엑셀만 저장함 | `run_pipeline()`을 직접 불러 결과를 JSON으로 저장 |
| `preconditions`, `expected_result` | `precondition`, `expected` |
| 상태 `ok`/`partial`/`failed` | 그대로 |
| `issues`의 `stage`, `kind`, `target`, `message` | `stage`는 `kind` 앞에 붙임 (`validate/duplicate`) |

### 01_testcases.json → 3호 입력

| 3호가 바라는 것 | 처리 |
|---|---|
| `id` | `tc_id` 그대로 |
| `precondition`이 비면 거부함. 1호 Mock TC 24개는 모두 비어 있어 24개 다 거부됨 | 3호에 넘길 때만 `없음`을 넣고, `issues`에 남김 |
| TC에 비밀번호나 도서 이름이 없으면 LLM이 지어냄 | Ollama 모드에서 TC의 근거 요구사항(`req_ids`) 설명을 3호의 화면 안내 뒤에 붙임 |
| 기대결과의 큰따옴표 문구를 assert에서 찾음 | 고치지 않음. SRS에 화면 문구를 큰따옴표로 적음 |

### 3호 결과 → 02_execution.json

| 3호 | 여기서 |
|---|---|
| `runs["정상"]`, `runs["버그 5개"]` | `normal`, `buggy` |
| `PASS`, `FAIL`, `실행 오류`, `생성 실패` | `pass`, `fail`, `error`, `not_generated` |
| `FAIL`에는 예외 이름이 없음 | 3호는 AssertionError만 `FAIL`로 정하므로 `AssertionError` |
| `실행 오류`는 `TimeoutError: ...`처럼 이름이 앞에 붙기도 함 | 이름이 있으면 `error_type`으로, 없으면 `null` |
| `metrics` | 쓰지 않음. TC 번호가 3호 정답표와 달라 `caused_by`로 다시 셈 |

### 02_execution.json → 2호 입력

`fail`과 `error`인 실행만 넘깁니다. `not_generated`는 실행 로그가 없으므로 넘기지 않고 리포트에만 남깁니다.

| 2호가 읽는 파일 | 처리 |
|---|---|
| `junit.xml` | `error_type`을 `type`에, `log`를 `message`에 |
| `console.log` | `log` 그대로 |
| `spec.txt` | TC와 요구사항 전체. 테스트가 틀렸는지 판단할 기준 |
| `test_source.txt` | 3호가 만든 테스트 코드 |
| `system.log` | 만들지 않음. 3호가 시스템 정보를 남기지 않고, 2호는 파일이 없어도 동작함 |

`error_type`은 빠지면 안 됩니다. 3호를 실제로 돌려 나온 버그 5개의 실패 로그를 2호 규칙 분류기에 넣어 보니, 없을 때는 5개 모두 `unknown`, 있을 때는 5개 모두 `product_defect`였습니다.

### 2호 → 03_triage.json

| 2호 | 여기서 |
|---|---|
| `prediction.label`, `reason`, `evidence` | 그대로 |
| `report` | Ollama일 때만 `defect_report`로. Mock 리포트는 내용이 의미 없어 `null` |

## Mock 모드

| 단계 | 그대로 쓰면 | 할 일 |
|---|---|---|
| 1호 | "FR-01 요구사항에 기술된 동작을 수행한다" 같은 틀 문장만 나와 테스트로 만들 수 없음 | 요구사항 추출은 1호 규칙을 그대로 쓰고, TC만 `mock/<앱>/testcases.json`에서 줌 |
| 3호 | 코드가 `TC-01`~`TC-20`에만 있어 `TC-FR-01-01`은 전부 "생성 실패" | 생성기를 여기 두고 `mock/<앱>/playwright/`의 코드를 돌려줌 |
| 2호 | LLM Mock은 무엇이든 `product_defect`로 답함 | 규칙 기반 분류기를 씀. 실제 로그를 읽고 판정함 |

1호와 3호의 Mock은 사람이 미리 써 둔 답이므로, Mock 결과는 흐름 확인용이고 LLM 성능이 아닙니다.

## 알려진 한계

2호는 `spec.txt`와 `test_source.txt`를 함께 받으면 "테스트 코드 문제"(`test_defect`)로도 분류합니다. 정상 앱에서도 실패했는지는 채점용 정답이라 2호에 알리지 않습니다. Mock 모드의 규칙은 로그 모양만 보므로 기대결과가 틀린 테스트는 가려내지 못하고, 버튼을 못 찾아 난 `TimeoutError`도 `environment`가 됩니다. 그래서 `error`는 버그 발견으로 세지 않고, 리포트에서 `fail`과 나눠 보여 줍니다.

1호는 TC를 만들 때 요구사항의 제목과 설명만 모델에 줍니다. SRS의 다른 장에 있는 계정이나 데이터는 전달되지 않습니다. 그래서 이 저장소의 SRS는 필요한 시연용 계정과 데이터를 요구사항 설명에 함께 적습니다. 다른 SRS를 넣을 때도 마찬가지입니다.
