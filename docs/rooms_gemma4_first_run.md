# QA 파이프라인 리포트 run_20261225_005705

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 회의실 예약 앱 |
| 전체 소요 시간 | 907.1초 |
| 심은 버그 중 잡은 수 | 2/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 237.1초 | 요구사항 7개, TC 35개 |
| Playwright 실행 (3호) | 일부 실패 | 439.7초 | 정상 앱 PASS 16/35, 버그 앱 FAIL 10/35 |
| 실패 분류 (2호) | 성공 | 230.2초 | 실패 40건 중 결함 29건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 회의실을 찾을 때 수용 인원이 입력한 수와 같은 회의실이 빠진다. | 잡음 | TC-FR-02-01, TC-FR-02-03, TC-FR-02-04 |
| BUG-02 | 시작 시간과 종료 시간이 같은 예약을 받는다. | 놓침 | - |
| BUG-03 | 수용 인원을 넘는 예약을 받는다. | 놓침 | - |
| BUG-04 | 시작 시간이 다르면 겹치는 예약을 받는다. | 놓침 | - |
| BUG-05 | 취소한 예약이 회의실 시간을 계속 차지한다. | 잡음 | TC-FR-07-02 |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-01 | 최소 수용 인원 입력 시 조건에 맞는 회의실 목록 표시 (Positive) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-03 | 최소 수용 인원 최댓값 경계값 테스트 (Boundary) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-04 | 최소 수용 인원 최솟값 경계값 테스트 (Boundary) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-05 | 예약 가능 시간 범위를 벗어난 시작 시간(08:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-05 | 예약 가능 시간 범위를 벗어난 시작 시간(08:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위를 벗어난 종료 시간(19:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위를 벗어난 종료 시간(19:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-01 | 정상적인 예약 시간 설정 (시작 시간보다 늦은 종료 시간) | 정상 앱 | FAIL | 결함 | Page URL expected to be 're.compile('http://127.0.0.1:52604/my')' |
| TC-FR-04-01 | 정상적인 예약 시간 설정 (시작 시간보다 늦은 종료 시간) | 버그 앱 | FAIL | 결함 | Page URL expected to be 're.compile('http://127.0.0.1:52612/my')' |
| TC-FR-04-04 | 예약 가능 시간 범위 최댓값 (18:00) 설정 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-04-04 | 예약 가능 시간 범위 최댓값 (18:00) 설정 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-04-05 | 예약 가능 시간 범위 밖의 시간 설정 (08:00) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-05 | 예약 가능 시간 범위 밖의 시간 설정 (08:00) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-06 | 예약 가능 시간 범위 밖의 시간 설정 (19:00) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-06 | 예약 가능 시간 범위 밖의 시간 설정 (19:00) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-05-01 | 정상적인 참석 인원 예약 (수용 인원 이내) | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-01 | 정상적인 참석 인원 예약 (수용 인원 이내) | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-02 | 최소 참석 인원 경계값 테스트 (1명) | 정상 앱 | 실행 오류 | 결함 | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| TC-FR-05-02 | 최소 참석 인원 경계값 테스트 (1명) | 버그 앱 | 실행 오류 | 결함 | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| TC-FR-05-03 | 최대 참석 인원 경계값 테스트 (수용 인원 일치) | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-03 | 최대 참석 인원 경계값 테스트 (수용 인원 일치) | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-04 | 1명 미만 참석 인원 입력 시 거부 | 정상 앱 | 실행 오류 | 결함 | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| TC-FR-05-04 | 1명 미만 참석 인원 입력 시 거부 | 버그 앱 | 실행 오류 | 결함 | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| TC-FR-05-05 | 수용 인원 초과 참석 인원 입력 시 거부 | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-05 | 수용 인원 초과 참석 인원 입력 시 거부 | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-06 | 수용 인원 바로 밖 경계값 테스트 (수용 인원 + 1) | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-06 | 수용 인원 바로 밖 경계값 테스트 (수용 인원 + 1) | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-06-02 | 이미 예약된 시간과 겹치는 예약 거부 | 정상 앱 | 실행 오류 | 환경 문제 | Error: Page.goto: Navigation to "http://127.0.0.1:61984/reserve" is interrupted by another navigation to "chrome-erro... |
| TC-FR-06-02 | 이미 예약된 시간과 겹치는 예약 거부 | 버그 앱 | 실행 오류 | 결함 | Error: Page.goto: Navigation to "http://127.0.0.1:59562/reserve" is interrupted by another navigation to "chrome-erro... |
| TC-FR-06-06 | 예약 가능 시간 범위를 벗어난 예약 거부 (경계값) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-06-06 | 예약 가능 시간 범위를 벗어난 예약 거부 (경계값) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-07-02 | 예약 취소 시 내 예약 화면 및 회의실 현황 반영 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '없음' |
| TC-FR-07-03 | 타인의 예약 취소 시도 (권한 확인) | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-07-03 | 타인의 예약 취소 시도 (권한 확인) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |

### TC-FR-02-01 결함 리포트 초안 (LLM, 참고용): 회의실 현황 페이지에서 '노을' 회의실 행(row)을 찾을 수 없음

테스트 코드에서 '노을'이라는 텍스트를 포함하는 'room-row' ID의 요소를 찾으려 했으나, Aria snapshot 상에 해당 데이터가 존재하지 않습니다. 현재 화면에는 '바다'와 '숲' 회의실 정보만 표시되고 있습니다.

의심 위치: 알 수 없음

### TC-FR-02-03 결함 리포트 초안 (LLM, 참고용): 회의실 현황 페이지에서 '숲' 텍스트를 포함한 room-row 요소 미노출

테스트 코드에서 '숲' 텍스트를 포함하는 'room-row' 요소를 찾으려 했으나, 실제 페이지에는 해당 요소가 존재하지 않습니다. Aria snapshot 확인 결과 '조건에 맞는 회의실이 없습니다.'라는 문구만 표시되고 있습니다.

의심 위치: 알 수 없음

### TC-FR-02-04 결함 리포트 초안 (LLM, 참고용): 회의실 현황 목록에서 '새벽' 텍스트를 포함한 row를 찾을 수 없음

테스트 코드에서 '새벽'이라는 텍스트를 포함하는 'room-row' 요소를 찾으려 했으나, Aria snapshot 상의 테이블에는 '노을', '바다', '숲' 데이터만 존재합니다. 해당 데이터가 화면에 렌더링되지 않았거나 데이터 조회 결과에 포함되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-03-01 결함 리포트 초안 (LLM, 참고용): 예약 목록에서 '새벽' 행을 찾을 수 없음 (reservation-row)

테스트 코드에서 'reservation-row' ID를 가진 요소 중 '새벽' 텍스트를 포함하는 요소를 찾으려 했으나, Aria snapshot 상에 해당 요소가 존재하지 않습니다. 현재 화면은 예약 입력 폼(회의실 예약) 페이지로 추정되며, 예약 목록 페이지가 아니기 때문에 발생한 오류로 보입니다.

의심 위치: 알 수 없음

### TC-FR-03-01 결함 리포트 초안 (LLM, 참고용): 예약 목록에서 '새벽' 행을 찾을 수 없음 (reservation-row)

테스트 코드에서 'reservation-row' ID를 가진 요소 중 '새벽' 텍스트를 포함하는 요소를 찾으려 했으나, Aria snapshot 상에 해당 요소가 존재하지 않습니다. 현재 화면은 예약 입력 폼(회의실 예약) 페이지로 추정되며, 예약 완료 후의 목록 페이지가 아닌 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-03-03 결함 리포트 초안 (LLM, 참고용): 예약 행(reservation-row) 요소가 화면에 표시되지 않음

테스트 코드에서 'reservation-row' ID를 가진 요소를 찾으려 했으나, Aria snapshot 상에 해당 요소가 존재하지 않습니다. '참석 인원은 1명 이상이어야 합니다'라는 경고(alert)가 표시된 것으로 보아, 유효성 검사 실패로 인해 예약 결과 행이 렌더링되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-03-03 결함 리포트 초안 (LLM, 참고용): 예약 행(reservation-row) 요소가 화면에 표시되지 않음

테스트 코드에서 'reservation-row' ID를 가진 요소를 찾으려 했으나, Aria snapshot 상에 해당 요소가 존재하지 않습니다. '참석 인원은 1명 이상이어야 합니다'라는 경고(alert)가 표시된 것으로 보아, 유효성 검사 실패로 인해 예약 결과 행이 렌더링되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-03-04 결함 리포트 초안 (LLM, 참고용): reservation-row(숲) 요소가 화면에 표시되지 않음

테스트 코드에서 'reservation-row' ID를 가진 요소 중 '숲'이라는 텍스트를 포함하는 요소를 찾으려 했으나, 해당 요소가 타임아웃 내에 나타나지 않았습니다. Aria snapshot 상으로는 예약 폼의 입력 상태만 확인되며, 예약 결과 행(row)이 렌더링되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-03-04 결함 리포트 초안 (LLM, 참고용): reservation-row(숲) 요소가 화면에 표시되지 않음

테스트 코드에서 'reservation-row' ID를 가진 요소 중 '숲'이라는 텍스트를 포함하는 요소를 찾으려 했으나, 해당 요소가 타임아웃 내에 나타나지 않았습니다. Aria snapshot 상으로는 예약 폼의 입력 상태만 확인되며, 예약 결과 행(row)이 렌더링되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-04-01 결함 리포트 초안 (LLM, 참고용): 페이지 URL이 /my가 아닌 /reserve로 이동하는 결함

테스트는 페이지 URL이 '/my'가 될 것을 기대했으나, 실제로는 '/reserve' 페이지가 로드되었습니다. Aria snapshot을 통해 '회의실 예약' 페이지의 요소들이 노출된 것으로 보아, 의도한 페이지로의 이동이 실패했거나 잘못된 페이지로 리다이렉트된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-04-01 결함 리포트 초안 (LLM, 참고용): 페이지 URL이 /my가 아닌 /reserve로 이동하는 결함

테스트는 페이지 URL이 /my를 포함할 것을 기대했으나, 실제로는 /reserve 페이지가 로드되었습니다. Aria snapshot을 통해 '회의실 예약' 페이지의 요소들이 노출된 것으로 보아, 의도한 페이지로의 이동이 실패했거나 잘못된 페이지로 리다이렉트된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-04-04 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 표시되지 않음

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할의 요소가 존재하지 않습니다. '참석 인원은 1명 이상이어야 합니다.'라는 alert 요소는 존재하지만 status 역할로 정의되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-04-04 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 표시되지 않음

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할의 요소가 존재하지 않습니다. '참석 인원은 1명 이상이어야 합니다.'라는 alert 요소는 존재하지만 status 역할로 정의되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-05-01 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-01)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-01 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-01)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-02 결함 리포트 초안 (LLM, 참고용): Page.select_option() 호출 시 'selector' 인자 누락으로 인한 TypeError

Page.select_option() 함수를 호출할 때 필수 인자인 'selector'가 전달되지 않아 TypeError가 발생했습니다. 코드 내에서 해당 함수를 호출하는 부분에 인자가 누락되었을 가능성이 높습니다.

의심 위치: 알 수 없음

### TC-FR-05-02 결함 리포트 초안 (LLM, 참고용): Page.select_option() 호출 시 'selector' 인자 누락으로 인한 TypeError

Page.select_option() 함수를 호출할 때 필수 인자인 'selector'가 전달되지 않아 TypeError가 발생했습니다. 코드 내에서 해당 함수를 호출하는 부분에 인자가 누락되었을 가능성이 높습니다.

의심 위치: 알 수 없음

### TC-FR-05-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): Page.select_option() 호출 시 'selector' 인자 누락으로 인한 TypeError

Page.select_option() 함수를 호출할 때 필수 인자인 'selector'가 전달되지 않아 TypeError가 발생했습니다. 코드 내에서 해당 함수를 호출하는 부분에 인자가 누락되었을 가능성이 높습니다.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): Page.select_option() 호출 시 'selector' 인자 누락으로 인한 TypeError

Page.select_option() 함수를 호출할 때 필수 인자인 'selector'가 전달되지 않아 TypeError가 발생했습니다. 코드 내에서 해당 함수를 호출하는 부분에 인자가 누락되었을 가능성이 높습니다.

의심 위치: 알 수 없음

### TC-FR-05-05 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-05)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-05 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-05)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-06 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-06)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-06 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-06)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-06-02 결함 리포트 초안 (LLM, 참고용): Page.goto: Navigation to /reserve interrupted by chrome-error://chromewebdata/

페이지 이동 중 'chrome-error://chromewebdata/'로의 다른 내비게이션이 발생하여 원래의 요청이 중단되었습니다. 이는 브라우저 수준에서 에러 페이지로 리다이렉트되었음을 의미합니다.

의심 위치: 알 수 없음

### TC-FR-07-02 결함 리포트 초안 (LLM, 참고용): 새벽 시간대 room-times 텍스트가 '없음'이 아닌 '09:00~10:00'으로 표시됨

새벽 시간대 필터링 조건에 해당하는 'room-times' 요소의 텍스트가 기대값인 '없음'이 아닌 '09:00~10:00'으로 렌더링되었습니다. 시스템이 해당 시간대에 대해 '없음'을 반환해야 하나 실제 데이터가 노출된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-07-03 결함 리포트 초안 (LLM, 참고용): AssertionError: 'alert' 역할의 요소가 화면에 표시되지 않음

테스트 코드에서 'alert' 역할을 가진 요소를 찾으려 했으나, Aria snapshot 상에 해당 요소가 존재하지 않아 타임아웃이 발생했습니다. 현재 화면에는 'status' 요소와 'heading', 'paragraph' 요소만 확인됩니다.

의심 위치: 알 수 없음

### TC-FR-07-03 결함 리포트 초안 (LLM, 참고용): AssertionError: 'alert' 역할의 요소가 화면에 표시되지 않음 (TC-FR-07-03)

테스트 코드에서 'alert' 역할을 가진 요소를 찾으려 했으나, 타임아웃 내에 해당 요소가 나타나지 않았습니다. Aria snapshot 상에는 'status' 요소가 존재하지만, 해당 요소가 'alert' 역할을 포함하고 있는지 확인이 필요합니다.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| Playwright 실행 (3호) | TC-FR-03-02 | normal/not_generated | 화면 내용을 확인하는 assert 또는 expect가 없다. |
| Playwright 실행 (3호) | TC-FR-03-02 | buggy/not_generated | 화면 내용을 확인하는 assert 또는 expect가 없다. |
| Playwright 실행 (3호) | TC-FR-03-05 외 4개 | normal/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-03-05 외 4개 | buggy/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-01 외 3개 | normal/error | ValidationError: selector: expected string, got object |
| Playwright 실행 (3호) | TC-FR-05-01 외 3개 | buggy/error | ValidationError: selector: expected string, got object |
| Playwright 실행 (3호) | TC-FR-05-02 외 1개 | normal/error | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| Playwright 실행 (3호) | TC-FR-05-02 외 1개 | buggy/error | TypeError: Page.select_option() missing 1 required positional argument: 'selector' |
| Playwright 실행 (3호) | TC-FR-06-02 | normal/error | Error: Page.goto: Navigation to "http://127.0.0.1:61984/reserve" is interrupted by another navigation to "chrome-erro... |
| Playwright 실행 (3호) | TC-FR-06-02 | buggy/error | Error: Page.goto: Navigation to "http://127.0.0.1:59562/reserve" is interrupted by another navigation to "chrome-erro... |
