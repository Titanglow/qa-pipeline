# QA 파이프라인 리포트 run_20261226_153619

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 할 일 관리 앱 |
| 전체 소요 시간 | 1168.1초 |
| 심은 버그 중 잡은 수 | 2/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 68.9초 | 요구사항 7개, TC 58개 |
| Playwright 실행 (3호) | 일부 실패 | 891.4초 | 정상 앱 PASS 42/58, 버그 앱 FAIL 18/58 |
| 실패 분류 (2호) | 성공 | 207.8초 | 실패 42건 중 결함 12건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 예상 시간을 가장 긴 8시간으로 입력하면 등록을 거부한다. | 잡음 | TC-FR-02-05, TC-FR-03-02, TC-FR-04-06, TC-FR-05-04, TC-FR-06-06, TC-FR-07-07, TC-FR-03-10, TC-FR-07-14, TC-FR-03-15 |
| BUG-02 | 다른 담당자가 진행 중인 할 일까지 세어 시작을 막는다. | 놓침 | - |
| BUG-03 | 할 일 목록이 중요도와 상관없이 등록한 순서로 나온다. | 놓침 | - |
| BUG-04 | 담당자별로 보면 완료한 할 일이 빠진다. | 놓침 | - |
| BUG-05 | 진행률의 소수점 아래를 버리지 않고 반올림한다. | 잡음 | TC-FR-07-10 |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-02 | 제목 미입력 시 등록 실패 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-02 | 제목 미입력 시 등록 실패 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-03 | 담당자 미선택 시 등록 실패 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-03 | 담당자 미선택 시 등록 실패 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-05 | 예상 시간 최댓값(8시간) 등록 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-02-06 | 예상 시간 범위 미달(0시간) 등록 시도 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| TC-FR-02-06 | 예상 시간 범위 미달(0시간) 등록 시도 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| TC-FR-03-02 | 정상적인 예상 시간 등록 (8시간) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-04-02 | 동시 진행 할 일 개수 제한 (2개 초과 시도) | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| TC-FR-04-02 | 동시 진행 할 일 개수 제한 (2개 초과 시도) | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| TC-FR-04-06 | 예상 시간 최댓값 입력 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-05-01 | 중요도에 따른 할 일 목록 정렬 확인 (높음 > 보통 > 낮음) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '['높음 할 일', '보통 할 일', '낮음 할 일']' |
| TC-FR-05-01 | 중요도에 따른 할 일 목록 정렬 확인 (높음 > 보통 > 낮음) | 버그 앱 | FAIL | 결함 | Locator expected to have text '['높음 할 일', '보통 할 일', '낮음 할 일']' |
| TC-FR-05-02 | 중요도가 같을 때 등록 순서에 따른 정렬 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-02 | 중요도가 같을 때 등록 순서에 따른 정렬 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-04 | 예상 시간 최댓값(8시간) 입력 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-05-05 | 예상 시간 범위 밖(0시간) 입력 시 오류 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-05-05 | 예상 시간 범위 밖(0시간) 입력 시 오류 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-05-06 | 예상 시간 범위 밖(9시간) 입력 시 오류 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-05-06 | 예상 시간 범위 밖(9시간) 입력 시 오류 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-06-02 | 담당자별 보기 - 완료된 할 일 포함 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| TC-FR-06-02 | 담당자별 보기 - 완료된 할 일 포함 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| TC-FR-06-04 | 담당자별 보기 - 정의되지 않은 담당자 선택 시도 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| TC-FR-06-04 | 담당자별 보기 - 정의되지 않은 담당자 선택 시도 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| TC-FR-06-05 | 담당자별 보기 - 예상 시간 최솟값 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '1시간' |
| TC-FR-06-05 | 담당자별 보기 - 예상 시간 최솟값 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '1시간' |
| TC-FR-06-06 | 담당자별 보기 - 예상 시간 최댓값 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-07-03 | 진행 중인 할 일이 진행률에 포함되지 않는지 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-03 | 진행 중인 할 일이 진행률에 포함되지 않는지 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-07 | 예상 시간 최댓값 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-03-10 | 경계값 예상 시간 입력 (8시간) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-07-10 | 할 일 3개 중 2개를 완료했을 때 진행률 소수점 버림 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '66%' |
| TC-FR-07-11 | 할 일 3개 중 3개를 완료했을 때 진행률 확인 | 정상 앱 | 실행 오류 | 결함 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-11 | 할 일 3개 중 3개를 완료했을 때 진행률 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-12 | 동시 진행 가능한 할 일 개수 제한 확인 (3개 시도) | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-12 | 동시 진행 가능한 할 일 개수 제한 확인 (3개 시도) | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-14 | 예상 시간 최댓값 확인 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-07-15 | 예상 시간 범위 바로 밖 입력 확인 (0시간) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-07-15 | 예상 시간 범위 바로 밖 입력 확인 (0시간) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-03-13 | 범위 초과 예상 시간 입력 (10시간) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-03-13 | 범위 초과 예상 시간 입력 (10시간) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-03-15 | 경계값 예상 시간 입력 (8시간) | 버그 앱 | FAIL | 결함 | Locator expected to be visible |

### TC-FR-02-05 결함 리포트 초안 (LLM, 참고용): 예상 시간 8시간 등록 시 등록 실패 및 알림 메시지 노출

예상 시간 8시간을 입력하고 등록 버튼을 클릭했으나, 시스템이 이를 유효한 범위로 인식하지 못하고 오류 메시지를 출력하며 등록을 거부한 것으로 보임. 요구사항에 따르면 8시간은 허용 범위에 포함되나, 현재 로직에서 8시간을 초과로 판단하고 있는 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-03-02 결함 리포트 초안 (LLM, 참고용): 할 일 등록 시 성공 메시지(status) 미표시 및 유효성 검사 오류

예상 시간 '8'을 입력했음에도 불구하고 시스템이 이를 유효하지 않은 값으로 판단하여 '예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.'라는 경고 메시지를 출력함. 이로 인해 등록 프로세스가 완료되지 않아 기대하는 성공 상태(status)가 나타나지 않음.

의심 위치: 알 수 없음

### TC-FR-04-06 결함 리포트 초안 (LLM, 참고용): 예상 시간 8시간 입력 시 등록 실패 및 경고 메시지 노출

예상 시간 8시간을 입력하고 등록 버튼을 클릭했으나, 시스템이 이를 유효한 범위로 인식하지 못하고 '예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.'라는 경고 메시지를 출력함. 이로 인해 할 일이 등록되지 않아 목록에서 확인이 불가능함.

의심 위치: 알 수 없음

### TC-FR-05-01 결함 리포트 초안 (LLM, 참고용): 할 일 목록 정렬 오류: '낮음' 우선 표시 및 텍스트 불일치

할 일 목록이 요구사항과 달리 '낮음', '높음', '보통' 순서로 표시됨. 또한, 기대값은 제목만 포함하나 실제 값은 행 전체의 텍스트(담당자, 중요도, 상태 등)를 포함하고 있음.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): 예상 시간 8시간 입력 시 등록 실패 및 경고 메시지 노출 (FR-03)

예상 시간 8시간을 입력하고 등록 버튼을 클릭했으나, 시스템이 이를 유효한 범위로 인식하지 못하고 '예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.'라는 경고 메시지를 출력함. 이로 인해 할 일이 등록되지 않아 목록 화면에서 확인이 불가능함.

의심 위치: 알 수 없음

### TC-FR-06-06 결함 리포트 초안 (LLM, 참고용): 담당자별 보기에서 등록한 할 일이 표시되지 않음 (문가람)

담당자별 보기에서 '문가람'을 선택했으나 등록된 할 일이 목록에 나타나지 않고 '할 일이 없습니다.' 메시지가 출력됨. 데이터 조회 로직이나 필터링 조건에서 결함이 발생한 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-07-07 결함 리포트 초안 (LLM, 참고용): 할 일 등록 시 예상 시간 8시간 입력 시 등록 실패 및 경고 메시지 노출

예상 시간을 8시간으로 입력하고 등록 버튼을 클릭했으나, 시스템에서 이를 유효하지 않은 값으로 판단하여 '예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.'라는 경고 메시지를 출력함. 이로 인해 할 일이 생성되지 않아 테스트가 실패함.

의심 위치: 알 수 없음

### TC-FR-03-10 결함 리포트 초안 (LLM, 참고용): 경계값(8시간) 입력 시 등록 실패 및 오류 메시지 노출

예상 시간 '8'을 입력하고 등록 버튼을 클릭했으나, 시스템이 이를 유효한 범위로 인식하지 못하고 오류 메시지를 출력함. 이로 인해 할 일이 등록되지 않고 목록 화면으로 이동하지 못해 진행률(progress) 요소를 찾을 수 없음.

의심 위치: 알 수 없음

### TC-FR-07-10 결함 리포트 초안 (LLM, 참고용): 할 일 진행률 표시 시 소수점 버림 처리 오류 (67% 표시)

할 일 3개 중 2개를 완료했을 때 진행률은 66.66...%이며 요구사항에 따라 소수점 버림 시 66%가 되어야 하나, 실제로는 반올림 또는 올림이 적용되어 67%로 표시됨.

의심 위치: 알 수 없음

### TC-FR-07-11 결함 리포트 초안 (LLM, 참고용): 할 일 등록 화면 이동 실패: 제목 입력 필드 로케이터 탐색 불가

로그인 성공 후 할 일 등록 화면으로 이동하는 과정에서 '제목' 라벨을 가진 입력 필드를 찾지 못해 타임아웃이 발생했습니다. 로그인 후의 페이지 전환이 정상적으로 이루어지지 않았거나, 등록 화면의 UI 구조가 변경되었을 가능성이 있습니다.

의심 위치: 알 수 없음

### TC-FR-07-14 결함 리포트 초안 (LLM, 참고용): 예상 시간 8시간 입력 시 등록 실패 및 경고 메시지 노출

예상 시간을 8시간으로 입력하고 등록 버튼을 클릭했으나, 시스템이 이를 유효한 범위로 인식하지 못하고 '예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.'라는 경고 메시지를 출력함. 이로 인해 할 일이 생성되지 않아 테스트가 실패함.

의심 위치: 알 수 없음

### TC-FR-03-15 결함 리포트 초안 (LLM, 참고용): 예상 시간 8시간 입력 시 등록 실패 및 경고 메시지 노출 (FR-03)

예상 시간 8시간은 허용 범위 내의 경계값임에도 불구하고, 시스템이 이를 유효하지 않은 값으로 판단하여 등록을 거부하고 경고 메시지를 표시함. 요구사항 FR-03에 따라 8시간도 등록 가능해야 하나 로직에서 제외된 것으로 추정됨.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | TC-FR-03-05 외 1개 | validate/invented_number | 요구사항에 없는 숫자(10)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-07-04 | validate/invented_number | 요구사항에 없는 숫자(66.66)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-03-06 | validate/invented_number | 요구사항에 없는 숫자(4)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-03-07 | validate/invented_number | 요구사항에 없는 숫자(0.5)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-03-12 | validate/invented_number_warning | 요구사항에 없는 숫자(0.5)가 있습니다. 확인이 필요합니다 |
| TC 생성 (1호) | TC-FR-03-13 | validate/invented_number_warning | 요구사항에 없는 숫자(10)가 있습니다. 확인이 필요합니다 |
| Playwright 실행 (3호) | TC-FR-02-06 외 1개 | normal/error | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| Playwright 실행 (3호) | TC-FR-02-06 외 1개 | buggy/error | TypeError: Locator.filter() got an unexpected keyword argument 'has_role' |
| Playwright 실행 (3호) | TC-FR-05-02 외 3개 | normal/error | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-02 외 3개 | buggy/error | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-06-02 | normal/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-06-02 | buggy/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-06-04 | normal/error | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| Playwright 실행 (3호) | TC-FR-06-04 | buggy/error | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
