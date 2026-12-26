# Mock 답

Mock 모드에서 LLM 대신 쓰는, 사람이 미리 써 둔 답입니다. `library/`는 `srs/library_app_srs.md`, `rooms/`는 `srs/room_app_srs.md`, `shop/`은 `srs/shop_app_srs.md`, `parcel/`은 `srs/parcel_app_srs.md`, `tasks/`는 `srs/task_app_srs.md`에만 맞으며 LLM 성능과 무관합니다.

| 파일 | 쓰는 곳 |
|---|---|
| `testcases.json` | 1호가 요구사항마다 받을 TC. 요구사항 설명이 SRS와 다르면 답하지 않고 실패합니다 |
| `playwright/<TC ID>.py` | 3호가 TC마다 받을 Playwright 코드 |
| `answer_key.json` | 심은 버그 설명과, Mock TC 중 그 버그를 잡아야 하는 TC. 리포트에는 설명만 쓰고, TC 목록은 검사에 씁니다 |

SRS의 요구사항 설명을 고치면 `testcases.json`의 `description`과 TC도 함께 고쳐야 합니다. 어긋나면 `pytest`가 실패합니다.

정답표는 버그를 하나씩만 켠 앱에서 확인했습니다. 버그마다 정답표에 적힌 TC만 FAIL이었고, 버그 없는 앱에서는 TC가 모두 PASS였습니다 (도서관 17개, 회의실 예약 19개, 온라인 문구점 20개, 택배 접수 18개, 할 일 관리 19개).
