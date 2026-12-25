# QA 파이프라인 리포트 run_20261225_111532

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 회의실 예약 앱 |
| 전체 소요 시간 | 742.2초 |
| 심은 버그 중 잡은 수 | 2/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 49.1초 | 요구사항 7개, TC 35개 |
| Playwright 실행 (3호) | 일부 실패 | 537.1초 | 정상 앱 PASS 21/35, 버그 앱 FAIL 7/35 |
| 실패 분류 (2호) | 성공 | 155.9초 | 실패 29건 중 결함 18건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 회의실을 찾을 때 수용 인원이 입력한 수와 같은 회의실이 빠진다. | 잡음 | TC-FR-02-03, TC-FR-02-04 |
| BUG-02 | 시작 시간과 종료 시간이 같은 예약을 받는다. | 놓침 | - |
| BUG-03 | 수용 인원을 넘는 예약을 받는다. | 놓침 | - |
| BUG-04 | 시작 시간이 다르면 겹치는 예약을 받는다. | 놓침 | - |
| BUG-05 | 취소한 예약이 회의실 시간을 계속 차지한다. | 잡음 | TC-FR-07-04 |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-03 | 최소 수용 인원 경계값 테스트: 수용 인원 4명 (Boundary) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-04 | 최소 수용 인원 경계값 테스트: 수용 인원 20명 (Boundary) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-05 | 예약 가능 시간 범위 밖의 시간(08:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-05 | 예약 가능 시간 범위 밖의 시간(08:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위 밖의 시간(19:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위 밖의 시간(19:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-03 | 시작 시간의 최솟값 설정 (09:00) | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-04-03 | 시작 시간의 최솟값 설정 (09:00) | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-04-05 | 시작 시간 범위 밖 설정 (08:00) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-05 | 시작 시간 범위 밖 설정 (08:00) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-06 | 종료 시간 범위 밖 설정 (19:00) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-06 | 종료 시간 범위 밖 설정 (19:00) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-05-03 | 참석 인원 수용 인원 초과 입력 시 거부 | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-03 | 참석 인원 수용 인원 초과 입력 시 거부 | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-04 | 최소 참석 인원 1명 입력 (경계값) | 정상 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-05-04 | 최소 참석 인원 1명 입력 (경계값) | 버그 앱 | 실행 오류 | 결함 | ValidationError: selector: expected string, got object |
| TC-FR-06-03 | 이미 예약된 시간과 겹치는 예약 거부 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-06-03 | 이미 예약된 시간과 겹치는 예약 거부 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-07-02 | 직원의 예약 취소 및 화면 반영 확인 | 정상 앱 | FAIL | 플래키 | Locator expected to have text '없음' |
| TC-FR-07-02 | 직원의 예약 취소 및 화면 반영 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '없음' |
| TC-FR-07-04 | 직원의 예약 취소 및 화면 반영 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '없음' |
| TC-FR-07-05 | 타인의 예약 취소 시도 (권한 없는 사용자) | 정상 앱 | 실행 오류 | 결함 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| TC-FR-07-05 | 타인의 예약 취소 시도 (권한 없는 사용자) | 버그 앱 | 실행 오류 | 결함 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |

### TC-FR-02-03 결함 리포트 초안 (LLM, 참고용): 회의실 현황 목록에서 '새벽' 텍스트를 포함한 행을 찾을 수 없음

테스트 코드에서 '새벽'이라는 텍스트를 포함하는 'room-row' 요소를 찾으려 했으나, Aria snapshot 상의 테이블에는 '노을', '바다', '숲' 데이터만 존재합니다. 해당 데이터가 화면에 렌더링되지 않았거나 데이터 조회 결과에 포함되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-02-04 결함 리포트 초안 (LLM, 참고용): 회의실 현황 페이지에서 '숲' 텍스트를 포함한 room-row 요소 미노출

테스트 코드에서 '숲' 텍스트를 포함하는 'room-row' 요소를 찾으려 했으나, 실제 페이지에는 '조건에 맞는 회의실이 없습니다.'라는 문구만 표시됨. 검색 조건이나 데이터 로딩 문제로 인해 해당 요소가 렌더링되지 않은 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-03-01 결함 리포트 초안 (LLM, 참고용): 내 예약 페이지에서 '새벽' 텍스트를 포함한 예약 행을 찾을 수 없음

테스트는 '새벽' 텍스트를 포함한 예약 행(reservation-row)이 화면에 표시될 것을 기대했으나, 실제 페이지에는 '예약이 없습니다.'라는 문구만 표시됨. 사용자의 예약 내역이 데이터베이스나 UI에 정상적으로 반영되지 않았을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-03-01 결함 리포트 초안 (LLM, 참고용): 내 예약 페이지에서 '새벽' 텍스트를 포함한 예약 행(reservation-row)을 찾을 수 없음

테스트는 '새벽' 텍스트를 포함한 예약 행이 화면에 표시될 것을 기대했으나, 실제 페이지에는 '예약이 없습니다.'라는 문구만 표시됨. 사용자의 예약 내역이 데이터베이스나 UI에 정상적으로 반영되지 않았을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-03-03 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 화면에 표시되지 않음

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할(role)을 가진 요소가 존재하지 않습니다. 시스템이 상태 메시지를 적절한 ARIA role로 제공하지 않거나 렌더링하지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-03-03 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 화면에 표시되지 않음

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할(role)을 가진 요소가 존재하지 않습니다. 시스템이 상태 메시지를 표시해야 하는 시점에 해당 요소가 렌더링되지 않았거나 잘못된 역할로 정의되었을 가능성이 있습니다.

의심 위치: 알 수 없음

### TC-FR-03-04 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 표시되지 않음 (TC-FR-03-04)

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할의 요소가 존재하지 않아 타임아웃이 발생함. 시스템이 '참석 인원은 1명 이상이어야 합니다.'라는 alert를 표시하고 있으나, 이것이 status 역할로 정의되지 않았을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-03-04 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 status 역할의 요소가 표시되지 않음 (TC-FR-03-04)

테스트 코드에서 get_by_role("status") 요소를 찾으려 했으나, Aria snapshot 상에 해당 역할의 요소가 존재하지 않아 타임아웃이 발생함. 시스템이 '참석 인원은 1명 이상이어야 합니다.'라는 alert를 표시하고 있으나, 이것이 status 역할로 정의되지 않았을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-04-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-04-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-04-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-04-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-03 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-03)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-04)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): ValidationError: selector에 문자열 대신 객체가 전달됨 (playwright::TC-FR-05-04)

Playwright 테스트 실행 중 selector 매개변수로 문자열이 아닌 객체가 전달되어 ValidationError이 발생했습니다. 입력값 검증 단계에서 타입 불일치가 발생한 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-07-02 결함 리포트 초안 (LLM, 참고용): 회의실 현황 페이지 '새벽' 행의 예약 시간 요소 찾기 실패

테스트 코드에서 '새벽'이라는 텍스트를 포함하는 행(room-row) 내의 'room_times' 요소를 찾으려 했으나, 해당 요소가 존재하지 않아 타임아웃이 발생했습니다. Aria snapshot 확인 결과 '새벽' 행에는 '09:00~10:00'이라는 값이 존재하지만, 테스트는 '없음'이라는 텍스트를 기대하고 있습니다.

의심 위치: 알 수 없음

### TC-FR-07-04 결함 리포트 초안 (LLM, 참고용): 새벽 시간대 room-times 텍스트가 '없음'이 아닌 '09:00~10:00'으로 표시됨

새벽 시간대 필터링 조건에 해당하는 'room-times' 요소의 텍스트가 기대값인 '없음'이 아닌 '09:00~10:00'으로 렌더링되었습니다. 시스템이 해당 시간대에 대해 '없음'을 반환해야 하나 실제 데이터가 노출된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-07-05 결함 리포트 초안 (LLM, 참고용): reservation-row 내 '취소' 버튼 클릭 시 5000ms 타임아웃 발생

특정 예약 행(새벽) 내의 '취소' 버튼을 찾는 과정에서 5000ms 동안 요소가 나타나지 않아 타임아웃이 발생했습니다. 해당 요소가 렌더링되지 않았거나, 선택자 조건이 일치하지 않는 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-07-05 결함 리포트 초안 (LLM, 참고용): reservation-row 내 '취소' 버튼 클릭 시 5000ms 타임아웃 발생

특정 예약 행(새벽) 내의 '취소' 버튼을 찾는 과정에서 5000ms 동안 요소가 나타나지 않아 타임아웃이 발생했습니다. 해당 버튼이 렌더링되지 않았거나, 선택자 조건이 일치하지 않는 것으로 추정됩니다.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | TC-FR-02-05 | validate/duplicate | TC-FR-02-02와 유사도 1.00로 중복이라 제외했습니다 |
| TC 생성 (1호) | TC-FR-05-06 | validate/duplicate | TC-FR-05-03와 유사도 1.00로 중복이라 제외했습니다 |
| TC 생성 (1호) | TC-FR-07-03 | validate/duplicate | TC-FR-07-01와 유사도 0.98로 중복이라 제외했습니다 |
| Playwright 실행 (3호) | TC-FR-03-02 | normal/not_generated | 화면 내용을 확인하는 assert 또는 expect가 없다. |
| Playwright 실행 (3호) | TC-FR-03-02 | buggy/not_generated | 화면 내용을 확인하는 assert 또는 expect가 없다. |
| Playwright 실행 (3호) | TC-FR-03-05 외 4개 | normal/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-03-05 외 4개 | buggy/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-04-03 외 2개 | normal/error | ValidationError: selector: expected string, got object |
| Playwright 실행 (3호) | TC-FR-04-03 외 2개 | buggy/error | ValidationError: selector: expected string, got object |
| Playwright 실행 (3호) | TC-FR-07-05 | normal/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-07-05 | buggy/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
