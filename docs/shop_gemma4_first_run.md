# QA 파이프라인 리포트 run_20261226_130856

## 요약

| 항목 | 값 |
|---|---|
| 결과 | 일부 실패 |
| 모드 | gemma4:12b |
| 테스트 대상 | 온라인 문구점 앱 |
| 전체 소요 시간 | 778.4초 |
| 심은 버그 중 잡은 수 | 3/5 |

## 단계

| 단계 | 상태 | 시간 | 내용 |
|---|---|---|---|
| TC 생성 (1호) | 성공 | 55.3초 | 요구사항 7개, TC 36개 |
| Playwright 실행 (3호) | 일부 실패 | 601.5초 | 정상 앱 PASS 27/36, 버그 앱 FAIL 11/36 |
| 실패 분류 (2호) | 성공 | 121.5초 | 실패 22건 중 결함 8건 |

## 심은 버그

| 버그 | 내용 | 결과 | 잡은 TC |
|---|---|---|---|
| BUG-01 | 가격을 글자로 비교해 가격순 정렬이 틀린다. | 놓침 | - |
| BUG-02 | 이미 담은 상품을 다시 담으면 수량을 더하지 않고 바꾼다. | 잡음 | TC-FR-03-02, TC-FR-03-06 |
| BUG-03 | 상품 금액이 정확히 30,000원일 때 배송비를 받는다. | 잡음 | TC-FR-04-03, TC-FR-05-04, TC-FR-06-04 |
| BUG-04 | 같은 쿠폰을 여러 번 적용할 수 있다. | 잡음 | TC-FR-05-06 |
| BUG-05 | 주문을 취소해도 재고가 돌아오지 않는다. | 놓침 | - |

## 실패한 테스트

| TC | 제목 | 앱 | 실행 결과 | 분류 | 로그 첫 줄 |
|---|---|---|---|---|---|
| TC-FR-02-02 | 낮은 가격순 정렬 기능 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: 'Locator' object is not callable |
| TC-FR-02-02 | 낮은 가격순 정렬 기능 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TypeError: 'Locator' object is not callable |
| TC-FR-03-02 | 이미 담은 상품 재담기 시 수량 합산 | 버그 앱 | FAIL | 결함 | Locator expected to have text '5개' |
| TC-FR-03-06 | 기존 수량과 합산 시 재고 한도에 정확히 맞춘 수량 담기 | 버그 앱 | FAIL | 결함 | Locator expected to have text '3개' |
| TC-FR-03-07 | 기존 수량과 합산 시 재고 한도를 초과하는 수량 담기 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have Value '1' |
| TC-FR-03-07 | 기존 수량과 합산 시 재고 한도를 초과하는 수량 담기 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have Value '1' |
| TC-FR-04-03 | 상품 금액 30,000원 경계값 확인 (무료 배송) | 버그 앱 | FAIL | 결함 | Locator expected to have text '0원' |
| TC-FR-04-05 | 할인 금액이 포함된 결제 금액 계산 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '40,000원' |
| TC-FR-04-05 | 할인 금액이 포함된 결제 금액 계산 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '40,000원' |
| TC-FR-05-04 | 배송비 경계값 확인 (30,000원) | 버그 앱 | FAIL | 결함 | Locator expected to have text '0원' |
| TC-FR-05-06 | 이미 적용된 쿠폰 재적용 시 메시지 및 할인 유지 확인 | 버그 앱 | FAIL | 결함 | Locator expected to contain text '이미 쿠폰을 적용했습니다.' |
| TC-FR-06-02 | 30,000원 미만의 상품 주문 시 배송비 3,000원 추가 확인 | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9개' |
| TC-FR-06-02 | 30,000원 미만의 상품 주문 시 배송비 3,000원 추가 확인 | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '9개' |
| TC-FR-06-04 | 배송비 무료 기준 경계값 확인 (30,000원) | 버그 앱 | FAIL | 결함 | Locator expected to have text '30,000원' |
| TC-FR-06-05 | 배송비 유료 기준 경계값 확인 (30,000원 미만) | 정상 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '32,999원' |
| TC-FR-06-05 | 배송비 유료 기준 경계값 확인 (30,000원 미만) | 버그 앱 | FAIL | 테스트 코드 문제 | Locator expected to have text '32,999원' |
| TC-FR-07-01 | 정상적인 주문 취소 및 재고 복구 확인 | 정상 앱 | FAIL | 결함 | Locator expected to have text '10개' |
| TC-FR-07-01 | 정상적인 주문 취소 및 재고 복구 확인 | 버그 앱 | FAIL | 결함 | Locator expected to have text '10개' |
| TC-FR-07-03 | 타인의 주문 취소 시도 (권한 없는 접근) | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| TC-FR-07-03 | 타인의 주문 취소 시도 (권한 없는 접근) | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| TC-FR-02-07 | 정의되지 않은 정렬 옵션 선택 시 처리 확인 | 정상 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| TC-FR-02-07 | 정의되지 않은 정렬 옵션 선택 시 처리 확인 | 버그 앱 | 실행 오류 | 테스트 코드 문제 | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |

### TC-FR-03-02 결함 리포트 초안 (LLM, 참고용): 장바구니 재담기 시 수량 합산 실패 (공책: 5개 기대, 3개 표시)

이미 장바구니에 담긴 상품을 다시 담을 때 기존 수량과 새 수량을 합산하지 않고, 새로 입력한 수량으로 덮어씌워지는 것으로 추정됨. 사전조건의 2개와 절차의 3개가 합산되어 5개가 되어야 하나, 실제로는 3개만 반영됨.

의심 위치: 알 수 없음

### TC-FR-03-06 결함 리포트 초안 (LLM, 참고용): 장바구니 합산 오류: 필통 수량 합산 시 기존 수량 누락 (2개)

장바구니에 이미 담긴 수량(1개)과 새로 추가하려는 수량(2개)을 합산할 때, 기존 수량이 반영되지 않고 새로 입력한 수량만 표시되는 것으로 추정됨. 합산 로직에서 기존 수량을 참조하지 않거나 덮어쓰는 결함이 발생한 것으로 보임.

의심 위치: 알 수 없음

### TC-FR-04-03 결함 리포트 초안 (LLM, 참고용): 장바구니 배송비 계산 오류: 상품 금액 30,000원 시 3,000원 표시 (cart/shipping_calc)

상품 금액이 정확히 30,000원인 경계값 조건에서 배송비가 무료(0원)로 처리되지 않고 3,000원으로 계산됨. 배송비 산정 로직에서 '30,000원 이상' 조건이 '30,000원 초과'로 잘못 구현되었을 가능성이 있음.

의심 위치: 알 수 없음

### TC-FR-05-04 결함 리포트 초안 (LLM, 참고용): 배송비 경계값 오류: 상품 금액 30,000원 시 배송비 3,000원 표시 (cart/shipping_calc)

상품 금액이 30,000원 이상일 때 배송비가 0원이 되어야 하나, 실제로는 3,000원이 표시됨. 배송비 계산 로직에서 경계값(30,000원)에 대한 조건문이 잘못 처리되었을 가능성이 높음.

의심 위치: 알 수 없음

### TC-FR-05-06 결함 리포트 초안 (LLM, 참고용): 중복 쿠폰 적용 시 알림 메시지 미표시 및 할인 금액 과다 계산

이미 적용된 쿠폰을 다시 적용했을 때 '이미 쿠폰을 적용했습니다.'라는 알림 메시지가 표시되지 않았습니다. 또한 할인 금액이 4,500원이 아닌 9,000원으로 중복 계산되어 표시되는 결함이 발생했습니다.

의심 위치: 알 수 없음

### TC-FR-06-04 결함 리포트 초안 (LLM, 참고용): 주문 내역의 결제 금액이 33,000원으로 잘못 표시됨 (order-total)

상품 금액 합계가 30,000원인 경우 배송비가 무료로 적용되어야 하나, 실제 결제 금액에 3,000원의 배송비가 포함된 것으로 추정됨. 배송비 무료 기준(30,000원 이상)에 대한 경계값 처리 로직에 결함이 있을 가능성이 높음.

의심 위치: 알 수 없음

### TC-FR-07-01 결함 리포트 초안 (LLM, 참고용): 주문 취소 후 재고 복구 확인 실패 (공책 재고 10개 미표시)

주문 취소 후 상품 목록 화면에서 '공책'의 재고가 10개로 복구되어야 하나, 테스트 코드에서 해당 요소를 찾지 못해 실패함. Aria snapshot 상으로는 '10개'라는 텍스트가 존재하므로, 특정 test-id를 가진 요소가 렌더링되지 않았거나 선택자가 일치하지 않는 것으로 추정.

의심 위치: 알 수 없음

### TC-FR-07-01 결함 리포트 초안 (LLM, 참고용): 주문 취소 후 공책 재고 복구 실패 (8개로 유지)

주문 취소 시 상품의 재고를 복구하는 로직이 정상적으로 작동하지 않았습니다. 테스트 결과 재고가 10개로 복구되지 않고 주문 전 상태인 8개로 유지되고 있습니다.

의심 위치: 알 수 없음

## 확인이 필요한 일

| 단계 | 대상 | 종류 | 내용 |
|---|---|---|---|
| Playwright 실행 (3호) | TC-FR-02-02 | normal/error | TypeError: 'Locator' object is not callable |
| Playwright 실행 (3호) | TC-FR-02-02 | buggy/error | TypeError: 'Locator' object is not callable |
| Playwright 실행 (3호) | TC-FR-04-04 | normal/not_generated | Ollama 오류 400: {"error":"the prompt is longer than the context length currently available to the model; shorten the p... |
| Playwright 실행 (3호) | TC-FR-04-04 | buggy/not_generated | Ollama 오류 400: {"error":"the prompt is longer than the context length currently available to the model; shorten the p... |
| Playwright 실행 (3호) | TC-FR-07-03 | normal/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-07-03 | buggy/error | TimeoutError: Locator.click: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-02-07 | normal/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
| Playwright 실행 (3호) | TC-FR-02-07 | buggy/error | TimeoutError: Locator.select_option: Timeout 5000ms exceeded. |
