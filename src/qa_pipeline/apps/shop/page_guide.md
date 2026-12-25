[화면 안내]
로그인 화면 (/login)
- 입력칸 라벨: "아이디", "비밀번호". 버튼: "로그인"
- 로그인에 성공하면 바로 상품 목록 화면(/products)으로 이동한다. 성공 메시지는 없다.

공통
- 로그인하면 위쪽에 회원의 이름(data-testid="user-name")과 링크 "상품 목록", "장바구니", "주문 내역", 버튼 "로그아웃"이 있다. 로그인 아이디는 화면에 나오지 않는다.
- 처리 결과 메시지는 data-testid="message"에 나온다. 오류 메시지는 role="alert", 성공 메시지는 role="status"다.
- 링크 이름과 화면 제목(heading)의 글자가 같다. 둘은 role로 구분한다.
- 금액은 "3,000원"처럼 쉼표와 "원"을 붙여, 수량과 재고는 "2개"처럼 "개"를 붙여 나온다.

상품 목록 화면 (/products)
- 선택 상자(select) 라벨: "정렬". 선택지: "등록순", "낮은 가격순", "높은 가격순". select_option(label="...")으로 고르고 버튼 "보기"를 누른다.
- 상품 하나가 한 줄(data-testid="product-row")이다. 줄 안에 상품 이름(data-testid="product-name"), 가격, 재고(data-testid="product-stock"), 입력칸 "수량", 버튼 "담기"가 있다.
- "수량"과 "담기"는 줄마다 있으므로 상품의 줄 안에서 찾는다. 수량에는 숫자만 넣는다.
- 담은 뒤에는 상품 목록 화면에 그대로 있다.

장바구니 화면 (/cart)
- 상품 하나가 한 줄(data-testid="cart-row")이다. 줄 안에 상품 이름, 수량(data-testid="cart-quantity"), 금액이 있다.
- 줄 아래에 상품 금액(data-testid="subtotal"), 할인 금액(data-testid="discount"), 배송비(data-testid="shipping"), 결제 금액(data-testid="total")이 있다.
- 입력칸 라벨: "쿠폰 번호". 버튼: "적용", "주문하기"
- 담은 상품이 없으면 위 내용 대신 data-testid="empty-cart"에 문구가 나온다.
- 주문에 성공하면 메시지와 함께 주문 내역 화면으로 이동한다.

주문 내역 화면 (/orders)
- 주문 하나가 한 줄(data-testid="order-row")이고 최근 주문이 위에 있다. 줄 안에 "공책 2개, 볼펜 1개" 같은 주문 상품, 결제 금액(data-testid="order-total"), 상태(data-testid="order-status"), 버튼 "취소"가 있다. 취소한 주문에는 버튼이 없다.
- 주문이 없으면 줄 대신 data-testid="no-order"에 문구가 나온다.
