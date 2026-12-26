# QA 파이프라인 리포트 run_20261226_134306

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 택배 접수 앱 |
| 전체 소요 시간 | 1144.5초 |
| 심은 버그 중 잡은 수 | 4/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 66.9초 | 요구사항 7개, TC 59개 |
| Playwright 실행 (3호) | 일부 실패 | 834.5초 | 정상 앱 PASS 37/59, 버그 앱 FAIL 27/59 |
| 실패 분류 (2호) | 성공 | 243.2초 | 실패 54건 중 결함 12건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 무게가 구간의 끝(5kg, 10kg)과 같으면 다음 구간의 요금을 받는다. | 잡음 | TC-FR-04-01, TC-FR-07-03, TC-FR-07-05, TC-FR-03-07, TC-FR-03-08, TC-FR-07-11, TC-FR-07-13 |
| BUG-02 | 제주로 보내도 추가 요금이 붙지 않는다. | 잡음 | TC-FR-04-01 |
| BUG-03 | 접수 내역에서 최근 접수가 맨 아래에 나온다. | 놓침 | - |
| BUG-04 | 이름의 첫 글자부터 맞아야만 검색된다. | 잡음 | TC-FR-06-02, TC-FR-06-03 |
| BUG-05 | 취소한 접수의 요금이 합계에 들어간다. | 잡음 | TC-FR-07-02 |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-02 | 받는 사람 미입력 시 접수 실패 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-02 | 받는 사람 미입력 시 접수 실패 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-06 | 무게 범위 초과(21kg) 접수 시도 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-02-06 | 무게 범위 초과(21kg) 접수 시도 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-03-01 | 무게 5kg 이하일 때 서울 지역 요금 확인 (4,000원) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '4,000원' |
| TC-FR-03-01 | 무게 5kg 이하일 때 서울 지역 요금 확인 (4,000원) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '4,000원' |
| TC-FR-03-02 | 무게 5kg을 넘고 10kg 이하일 때 부산 지역 요금 확인 (6,000원) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '6,000원' |
| TC-FR-03-02 | 무게 5kg을 넘고 10kg 이하일 때 부산 지역 요금 확인 (6,000원) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '6,000원' |
| TC-FR-03-03 | 무게 10kg을 넘고 20kg 이하일 때 서울 지역 요금 확인 (9,000원) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-03-03 | 무게 10kg을 넘고 20kg 이하일 때 서울 지역 요금 확인 (9,000원) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-04-01 | 제주 지역 5kg 이하 무게의 택배 요금 계산 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '7,000원' |
| TC-FR-04-04 | 제주 지역 10kg 이하 무게의 택배 요금 경계값 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-04-04 | 제주 지역 10kg 이하 무게의 택배 요금 경계값 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-04-06 | 제주 지역 20kg 이하 무게의 택배 요금 경계값 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '12,000원' |
| TC-FR-04-06 | 제주 지역 20kg 이하 무게의 택배 요금 경계값 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '12,000원' |
| TC-FR-05-02 | 취소한 접수 내역이 기존 위치에 유지되는지 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-02 | 취소한 접수 내역이 기존 위치에 유지되는지 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-07 | 허용되지 않는 지역 선택 시 접수 시도 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-05-07 | 허용되지 않는 지역 선택 시 접수 시도 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-06-02 | 받는 사람 이름의 중간 부분 일치 검색 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-06-03 | 받는 사람 이름의 뒷부분 일치 검색 | 버그 앱 | FAIL | 결함 | Locator expected to be visible |
| TC-FR-06-05 | 무게 최솟값 1kg 검색 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have count '1' |
| TC-FR-06-05 | 무게 최솟값 1kg 검색 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have count '1' |
| TC-FR-06-06 | 무게 최댓값 20kg 검색 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-06-06 | 무게 최댓값 20kg 검색 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-07-02 | 접수 취소 시 상태 변경 및 요금 합계 반영 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '0원' |
| TC-FR-07-03 | 무게 5kg 이하 접수 요금 경계값 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '4,000원' |
| TC-FR-07-05 | 무게 10kg 이하 접수 요금 경계값 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '6,000원' |
| TC-FR-03-06 | 무게 5kg 초과 및 10kg 이하일 때의 요금 확인 | 정상 앱 | FAIL | 결함 | Locator expected to have text '6,000원' |
| TC-FR-03-06 | 무게 5kg 초과 및 10kg 이하일 때의 요금 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '6,000원' |
| TC-FR-03-07 | 무게 5kg 경계값 확인 (5kg) | 버그 앱 | FAIL | 결함 | Locator expected to have text '4,000원' |
| TC-FR-03-08 | 무게 10kg 경계값 확인 (10kg) | 버그 앱 | FAIL | 결함 | Locator expected to have text '6,000원' |
| TC-FR-03-10 | 무게 20kg을 초과하는 경우의 요금 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-03-10 | 무게 20kg을 초과하는 경우의 요금 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-04-09 | 제주 지역 5kg 이하 무게의 택배 요금 계산 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '7,000원' |
| TC-FR-04-09 | 제주 지역 5kg 이하 무게의 택배 요금 계산 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '7,000원' |
| TC-FR-04-10 | 서울 지역 10kg을 넘고 20kg 이하 무게의 택배 요금 계산 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-04-10 | 서울 지역 10kg을 넘고 20kg 이하 무게의 택배 요금 계산 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9,000원' |
| TC-FR-04-11 | 부산 지역 5kg 이하 무게의 택배 요금 계산 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '4,000원' |
| TC-FR-04-11 | 부산 지역 5kg 이하 무게의 택배 요금 계산 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '4,000원' |
| TC-FR-04-13 | 제주 지역 10kg을 넘고 20kg 이하 무게의 택배 요금 경계값 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-04-13 | 제주 지역 10kg을 넘고 20kg 이하 무게의 택배 요금 경계값 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to be visible |
| TC-FR-04-14 | 제주 지역 20kg 이하 무게의 택배 요금 경계값 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '12,000원' |
| TC-FR-04-14 | 제주 지역 20kg 이하 무게의 택배 요금 경계값 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '12,000원' |
| TC-FR-05-08 | 접수 내역의 최신순 정렬 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-08 | 접수 내역의 최신순 정렬 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-05-13 | 허용되지 않는 지역 선택 시 접수 시도 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| TC-FR-05-13 | 허용되지 않는 지역 선택 시 접수 시도 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| TC-FR-07-10 | 취소된 접수의 요금이 합계에서 제외되는지 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-10 | 취소된 접수의 요금이 합계에서 제외되는지 확인 | 버그 앱 | 실행 오류 | 환경 문제 | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| TC-FR-07-11 | 무게 5kg 경계값 요금 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '4,000원' |
| TC-FR-07-12 | 무게 5kg 초과 경계값 요금 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '6,000원' |
| TC-FR-07-12 | 무게 5kg 초과 경계값 요금 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '6,000원' |
| TC-FR-07-13 | 무게 10kg 경계값 요금 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '6,000원' |

### TC-FR-04-01 결함 리포트 초안 (LLM, 참고용): 제주 지역 5kg 택배 요금 계산 시 제주 추가 요금 미적용 (6,000원)

제주 지역으로 배송 시 추가되는 3,000원이 요금 계산 로직에 반영되지 않았습니다. 5kg 이하 기본 요금인 4,000원에 제주 추가 요금이 더해져 7,000원이 되어야 하나, 기본 요금 체계에 따른 6,000원(또는 다른 계산 오류)이 출력된 것으로 보입니다.

의심 위치: 알 수 없음

### TC-FR-06-02 결함 리포트 초안 (LLM, 참고용): 받는 사람 이름 중간 부분 일치 검색 시 결과 미표시 (parcels)

받는 사람 이름 '홍길동'에 대해 '길'이라는 중간 글자로 검색했을 때, 시스템이 해당 데이터를 찾지 못하고 '접수 내역이 없습니다.'를 출력함. 요구사항 FR-06에 따라 이름의 중간 글자 포함 시에도 검색 결과가 표시되어야 하나, 현재 검색 로직이 이를 처리하지 못하는 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-06-03 결함 리포트 초안 (LLM, 참고용): 받는 사람 이름 일부 검색 시 '홍길동' 데이터 미표시 (parcels)

받는 사람 이름의 뒷부분인 '동'으로 검색했으나, '홍길동' 데이터가 검색 결과에 포함되지 않고 '접수 내역이 없습니다.' 메시지가 출력됨. 검색 로직이 부분 일치 검색을 제대로 수행하지 못하는 것으로 추정됨.

의심 위치: 알 수 없음

### TC-FR-07-02 결함 리포트 초안 (LLM, 참고용): 접수 취소 시 요금 합계에서 취소된 항목 금액이 제외되지 않음 (parcels)

접수 내역에서 특정 항목을 취소했을 때, 화면 하단의 요금 합계(fee-total)가 업데이트되지 않고 기존 금액을 유지하고 있습니다. 취소된 접수의 요금이 합계에서 제외되지 않는 로직 결함으로 추정됩니다.

의심 위치: 알 수 없음

### TC-FR-07-03 결함 리포트 초안 (LLM, 참고용): 무게 5kg 접수 시 요금이 4,000원이 아닌 6,000원으로 계산됨 (fee-total)

무게 5kg은 '5kg 이하' 조건에 해당하여 4,000원으로 계산되어야 하나, 시스템에서 6,000원으로 계산됨. 요금 계산 로직에서 경계값(5kg) 처리가 잘못되어 5kg 초과 조건으로 인식된 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-07-05 결함 리포트 초안 (LLM, 참고용): 무게 10kg 접수 시 요금이 6,000원이 아닌 9,000원으로 계산됨 (fee-total)

무게 10kg은 '5kg 초과 10kg 이하' 범위에 해당하여 6,000원으로 계산되어야 하나, 시스템에서 9,000원으로 계산됨. 요금 계산 로직에서 경계값(10kg) 처리가 잘못되었을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-03-06 결함 리포트 초안 (LLM, 참고용): 접수 내역 화면에서 요금(fee) 요소 미검출 및 '접수 내역이 없습니다.' 표시

택배 접수 후 접수 내역 화면으로 이동했으나, 접수된 데이터가 화면에 렌더링되지 않아 요금 요소(test-id='fee')를 찾을 수 없음. '접수 내역이 없습니다.'라는 메시지가 출력되는 것으로 보아 접수 프로세스가 정상적으로 완료되지 않았거나 데이터베이스에 저장되지 않은 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-03-06 결함 리포트 초안 (LLM, 참고용): 접수 내역 화면에서 요금(fee) 요소 미검출 및 '접수 내역이 없습니다.' 표시

택배 접수 후 접수 내역 화면으로 이동했으나, 접수된 데이터가 화면에 렌더링되지 않아 요금 요소(test-id='fee')를 찾을 수 없음. '접수 내역이 없습니다.'라는 메시지가 출력되는 것으로 보아 접수 프로세스가 정상적으로 완료되지 않았거나 데이터베이스에 저장되지 않은 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-03-07 결함 리포트 초안 (LLM, 참고용): 무게 5kg 경계값 요금 계산 오류 (5kg 입력 시 6,000원 표시)

무게 5kg 입력 시 요구사항에 따라 4,000원이 계산되어야 하나, 시스템에서 6,000원으로 계산됨. 요금 계산 로직에서 5kg을 초과(>)가 아닌 이하(<=) 조건 처리가 잘못되었을 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-03-08 결함 리포트 초안 (LLM, 참고용): 무게 10kg 서울 지역 접수 시 요금이 6,000원이 아닌 9,000원으로 표시됨

무게 10kg은 '5kg을 넘고 10kg 이하' 범위에 해당하여 6,000원이 계산되어야 하나, 시스템에서 9,000원으로 계산됨. 요금 계산 로직에서 경계값(10kg) 처리가 잘못되었거나 상위 구간(10kg 초과)으로 잘못 분류된 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-07-11 결함 리포트 초안 (LLM, 참고용): 무게 5kg 접수 시 요금 합계가 6,000원으로 잘못 표시됨 (fee-total)

무게 5kg은 요구사항에 따라 4,000원으로 계산되어야 하나, 실제 시스템에서는 6,000원으로 계산됨. 요금 계산 로직에서 5kg 경계값 처리가 잘못되었을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-07-13 결함 리포트 초안 (LLM, 참고용): 무게 10kg 서울 지역 접수 시 요금 9,000원 과다 계산 결함

무게 10kg이고 지역이 서울인 경우 요금이 6,000원으로 계산되어야 하나, 시스템에서 9,000원으로 계산됨. 요구사항에 따르면 10kg 이하인 경우 6,000원이 적용되어야 함.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | TC-FR-03-04 외 2개 | validate/invented_number | 요구사항에 없는 숫자(5.1)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-04-02 | validate/invented_number | 요구사항에 없는 숫자(15)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-04-05 외 1개 | validate/invented_number | 요구사항에 없는 숫자(10.1)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-04-07 외 1개 | validate/invented_number | 요구사항에 없는 숫자(20.1)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-04-08 | validate/invented_number | 요구사항에 없는 숫자(3)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-05-01 | validate/invented_number | 요구사항에 없는 숫자(5, 10)라 빼고 다시 생성합니다 |
| TC 생성 (1호) | TC-FR-04-12 | validate/duplicate | TC-FR-04-09와 유사도 1.00로 중복이라 제외했습니다 |
| TC 생성 (1호) | TC-FR-07-16 | validate/duplicate | TC-FR-07-15와 유사도 0.96로 중복이라 제외했습니다 |
| Playwright 실행 (3호) | TC-FR-05-02 외 2개 | normal/error | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-02 외 2개 | buggy/error | TimeoutError: Locator.fill: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-07 | normal/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-07 | buggy/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-05-13 | normal/error | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
| Playwright 실행 (3호) | TC-FR-05-13 | buggy/error | Error: Locator.fill: Error: Element is not an <input>, <textarea> or [contenteditable] element |
