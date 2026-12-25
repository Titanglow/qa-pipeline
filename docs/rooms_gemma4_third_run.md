# QA 파이프라인 리포트 run_20261225_123600

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 회의실 예약 앱 |
| 전체 소요 시간 | 671.7초 |
| 심은 버그 중 잡은 수 | 3/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 47.6초 | 요구사항 7개, TC 32개 |
| Playwright 실행 (3호) | 일부 실패 | 477.9초 | 정상 앱 PASS 21/32, 버그 앱 FAIL 10/32 |
| 실패 분류 (2호) | 성공 | 146.2초 | 실패 25건 중 결함 17건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 회의실을 찾을 때 수용 인원이 입력한 수와 같은 회의실이 빠진다. | 잡음 | TC-FR-02-01, TC-FR-02-03, TC-FR-02-04 |
| BUG-02 | 시작 시간과 종료 시간이 같은 예약을 받는다. | 잡음 | TC-FR-04-03 |
| BUG-03 | 수용 인원을 넘는 예약을 받는다. | 놓침 | - |
| BUG-04 | 시작 시간이 다르면 겹치는 예약을 받는다. | 놓침 | - |
| BUG-05 | 취소한 예약이 회의실 시간을 계속 차지한다. | 잡음 | TC-FR-07-02 |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-01 | 최소 수용 인원 입력 시 조건에 맞는 회의실 목록 표시 (정상 흐름) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-03 | 최소 수용 인원 경계값 테스트 - 수용 인원 4명 (경계값) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-04 | 최소 수용 인원 경계값 테스트 - 수용 인원 20명 (경계값) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-01 | 정상적인 회의실 예약 및 내 예약 화면 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-03 | 예약 가능 시간 범위의 최솟값(09:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-04 | 예약 가능 시간 범위의 최댓값(18:00) 예약 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-05 | 예약 가능 시간 범위를 벗어난 시간(08:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-05 | 예약 가능 시간 범위를 벗어난 시간(08:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위를 벗어난 시간(19:00) 예약 시도 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-03-06 | 예약 가능 시간 범위를 벗어난 시간(19:00) 예약 시도 | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-04-03 | 시작 시간과 종료 시간이 동일한 경우 (경계값) | 버그 앱 | FAIL | 결함 | Locator expected to contain text '종료 시간은 시작 시간보다 늦어야 합니다.' |
| TC-FR-05-03 | 최대 수용 인원 경계값 테스트 (4명) | 정상 앱 | FAIL | 결함 | Page URL expected to be 're.compile('http://127.0.0.1:64422/my')' |
| TC-FR-05-04 | 1명 미만 참석 인원 입력 시 거부 | 정상 앱 | FAIL | 결함 | Locator expected to contain text '참석 인원은 1명 이상이어야 합니다.' |
| TC-FR-05-05 | 수용 인원 초과 참석 인원 입력 시 거부 | 정상 앱 | FAIL | 결함 | Locator expected to contain text '수용 인원을 초과했습니다.' |
| TC-FR-05-05 | 수용 인원 초과 참석 인원 입력 시 거부 | 버그 앱 | FAIL | 결함 | Locator expected to contain text '수용 인원을 초과했습니다.' |
| TC-FR-06-02 | 이미 예약된 시간과 겹치는 예약 거부 | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-06-02 | 이미 예약된 시간과 겹치는 예약 거부 | 버그 앱 | 실행 오류 | 환경 문제 | TimeoutError: Page.goto: Timeout 5000ms exceeded. |
| TC-FR-06-04 | 앞 예약 시작 시간에 바로 종료하는 예약 거부 (경계값) | 정상 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-06-04 | 앞 예약 시작 시간에 바로 종료하는 예약 거부 (경계값) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-07-02 | 예약 취소 시 내 예약 화면 및 회의실 현황 반영 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '없음' |
| TC-FR-07-03 | 타인의 예약 취소 시도 (권한 없는 접근) | 정상 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-07-03 | 타인의 예약 취소 시도 (권한 없는 접근) | 버그 앱 | 실행 오류 | 플래키 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |

### TC-FR-02-01 결함 리포트 초안 (LLM, 참고용): 회의실 현황 페이지에서 '노을' 회의실 행(row)을 찾을 수 없음

테스트 코드에서 '노을'이라는 텍스트를 포함하는 'room-row' ID의 요소를 찾으려 했으나, Aria snapshot 상에 해당 데이터가 존재하지 않습니다. 현재 화면에는 '바다'와 '숲' 회의실 정보만 표시되고 있습니다.

의심 위치: 알 수 없음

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

### TC-FR-04-03 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 종료 시간 오류 알림(alert) 요소 미노출

회의실 예약 시 종료 시간이 시작 시간보다 늦어야 한다는 경고 메시지가 포함된 alert 요소가 화면에 나타나지 않았습니다. 테스트는 3000ms 동안 해당 텍스트를 포함한 alert를 기다렸으나 찾지 못해 실패했습니다.

의심 위치: 알 수 없음

### TC-FR-05-03 결함 리포트 초안 (LLM, 참고용): Page URL mismatch: Expected /my but got /reserve

테스트는 페이지 URL이 '/my'가 될 것을 기대했으나, 실제로는 '/reserve' 페이지가 로드되었습니다. Aria snapshot을 통해 '회의실 예약' 페이지의 요소들이 렌더링된 것으로 보아, 의도한 페이지로의 이동이 실패했거나 잘못된 페이지로 리다이렉트된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): 알림 메시지 불일치: '참석 인원' 오류 대신 '종료 시간' 오류 표시

테스트는 '참석 인원은 1명 이상이어야 합니다.'라는 메시지를 기대했으나, 실제로는 '종료 시간은 시작 시간보다 늦어야 합니다.'라는 메시지가 출력되었습니다. 이는 입력값에 대해 예상치 못한 유효성 검사 로직이 먼저 실행되었거나 잘못된 오류 메시지가 반환된 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-05-05 결함 리포트 초안 (LLM, 참고용): 알림 메시지 불일치: '수용 인원 초과' 대신 '종료 시간 오류' 출력

테스트는 '수용 인원을 초과했습니다.'라는 메시지를 기대했으나, 실제 시스템은 '종료 시간은 시작 시간보다 늦어야 합니다.'라는 메시지를 반환함. 입력값에 대한 유효성 검사 로직이 의도와 다르게 동작하거나 잘못된 에러 메시지를 노출하는 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-05-05 결함 리포트 초안 (LLM, 참고용): 회의실 예약 시 '수용 인원 초과' 알림(alert) 요소 미노출

회의실 예약 시 수용 인원을 초과했을 때 표시되어야 하는 '수용 인원을 초과했습니다.' 텍스트를 포함한 alert 요소가 화면에 나타나지 않았습니다. Aria snapshot 상에 해당 alert 역할(role)을 가진 요소가 존재하지 않는 것으로 보아, 예외 처리 로직이 실행되지 않았거나 UI에 반영되지 않은 것으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-06-04 결함 리포트 초안 (LLM, 참고용): AssertionError: get_by_role('alert') 요소를 찾을 수 없음

테스트 코드에서 'alert' 역할을 가진 요소를 기대했으나, Aria snapshot 상에 해당 요소가 존재하지 않아 타임아웃이 발생했습니다. 현재 화면에는 'status'와 'table' 요소만 확인됩니다.

의심 위치: 알 수 없음

### TC-FR-06-04 결함 리포트 초안 (LLM, 참고용): AssertionError: get_by_role('alert') 요소를 찾을 수 없음

테스트 코드에서 'alert' 역할을 가진 요소를 기대했으나, Aria snapshot 상에 해당 요소가 존재하지 않아 타임아웃이 발생했습니다. 현재 화면에는 'status'와 'table' 요소만 확인됩니다.

의심 위치: 알 수 없음

### TC-FR-07-02 결함 리포트 초안 (LLM, 참고용): 새벽 시간대 room-times 텍스트가 '없음'이 아닌 '09:00~10:00'으로 표시됨

새벽 시간대 필터링 조건에 해당하는 'room-times' 요소의 텍스트가 기대값인 '없음'이 아닌 '09:00~10:00'으로 렌더링되었습니다. 시스템이 해당 시간대에 대해 '없음'을 반환해야 하나 실제 데이터가 노출된 것으로 추정됩니다.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | TC-FR-05-06 | validate/duplicate | TC-FR-05-05와 유사도 1.00로 중복이라 제외했습니다 |
| Playwright 실행 (3호) | TC-FR-03-05 외 3개 | normal/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-03-05 외 2개 | buggy/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-06-02 | buggy/error | TimeoutError: Page.goto: Timeout 5000ms exceeded. |
