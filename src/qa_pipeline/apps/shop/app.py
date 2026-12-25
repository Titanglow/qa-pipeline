from __future__ import annotations

import os
from collections.abc import Iterable
from contextlib import AbstractContextManager
from dataclasses import dataclass, field
from enum import Enum
from functools import wraps

from flask import Flask, flash, redirect, render_template, request, session, url_for

from ..server import serve


class Bug(str, Enum):
    """일부러 심는 버그. 화면에는 버그 버전이라는 표시를 하지 않는다."""

    PRICE_SORTED_AS_TEXT = "BUG-01"
    ADDING_AGAIN_REPLACES = "BUG-02"
    FREE_SHIPPING_BOUNDARY = "BUG-03"
    COUPON_STACKS = "BUG-04"
    CANCEL_KEEPS_STOCK = "BUG-05"


ALL_BUGS = frozenset(Bug)

USERS = {"buyer1": ("shop1234", "한도윤"), "buyer2": ("cart5678", "오세린")}  # 아이디 -> 비밀번호, 이름
PRODUCTS = {"공책": (3000, 10), "가방": (45000, 2), "볼펜": (1500, 20), "필통": (12000, 3)}  # 이름 -> 가격, 재고
SORTS = {"registered": "등록순", "low": "낮은 가격순", "high": "높은 가격순"}
COUPON, COUPON_PERCENT = "SAVE10", 10
SHIPPING, FREE_SHIPPING_FROM = 3000, 30000


@dataclass
class Cart:
    items: dict[str, int] = field(default_factory=dict)  # 상품 -> 수량
    coupons: int = 0


@dataclass
class Order:
    number: int
    user_id: str
    items: dict[str, int]
    total: int
    cancelled: bool = False

    @property
    def summary(self) -> str:
        return ", ".join(f"{name} {quantity}개" for name, quantity in self.items.items())


def create_app(bugs: Iterable[Bug] = ()) -> Flask:
    """장바구니, 주문, 재고는 앱 인스턴스마다 처음 상태로 시작한다."""
    active_bugs = frozenset(bugs)
    stock = {name: count for name, (_, count) in PRODUCTS.items()}
    carts = {user_id: Cart() for user_id in USERS}
    orders: list[Order] = []

    app = Flask(__name__)
    app.secret_key = os.urandom(32)
    app.add_template_filter(lambda amount: f"{amount:,}원", "won")

    def login_required(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get("user_id") not in USERS:
                flash("로그인이 필요합니다.", "error")
                return redirect(url_for("login"))
            return view(*args, **kwargs)

        return wrapper

    def bill(cart: Cart) -> dict[str, int]:
        subtotal = sum(PRODUCTS[name][0] * quantity for name, quantity in cart.items.items())
        free = subtotal >= FREE_SHIPPING_FROM
        if Bug.FREE_SHIPPING_BOUNDARY in active_bugs:
            free = subtotal > FREE_SHIPPING_FROM
        shipping = 0 if free else SHIPPING
        discount = subtotal * COUPON_PERCENT // 100 * cart.coupons
        return {
            "subtotal": subtotal,
            "discount": discount,
            "shipping": shipping,
            "total": subtotal - discount + shipping,
        }

    @app.context_processor
    def inject():
        user = USERS.get(session.get("user_id"))
        return {"user_name": user[1] if user else None}

    @app.get("/")
    def index():
        return redirect(url_for("products"))

    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "GET":
            return render_template("login.html")
        user_id = request.form.get("user_id", "").strip()
        if user_id not in USERS or USERS[user_id][0] != request.form.get("password", ""):
            flash("아이디 또는 비밀번호가 올바르지 않습니다.", "error")
            return render_template("login.html"), 401
        session.clear()
        session["user_id"] = user_id
        return redirect(url_for("products"))

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.get("/products")
    @login_required
    def products():
        sort = request.args.get("sort", "registered")
        rows = [{"name": name, "price": price, "stock": stock[name]} for name, (price, _) in PRODUCTS.items()]
        if sort in ("low", "high"):
            as_text = Bug.PRICE_SORTED_AS_TEXT in active_bugs
            rows.sort(key=lambda r: str(r["price"]) if as_text else r["price"], reverse=sort == "high")
        return render_template("products.html", rows=rows, sorts=SORTS, sort=sort)

    @app.post("/cart/add")
    @login_required
    def add():
        items = carts[session["user_id"]].items
        name = request.form.get("name", "")
        text = request.form.get("quantity", "").strip()
        quantity = int(text) if text.isdecimal() else 0
        if name not in PRODUCTS:
            flash("없는 상품입니다.", "error")
        elif quantity < 1:
            flash("수량은 1개 이상이어야 합니다.", "error")
        elif items.get(name, 0) + quantity > stock[name]:
            flash("재고가 부족합니다.", "error")
        else:
            replaces = Bug.ADDING_AGAIN_REPLACES in active_bugs
            items[name] = quantity if replaces else items.get(name, 0) + quantity
            flash(f"'{name}' {quantity}개를 장바구니에 담았습니다.", "success")
        return redirect(url_for("products"))

    @app.get("/cart")
    @login_required
    def cart():
        mine = carts[session["user_id"]]
        rows = [
            {"name": name, "quantity": quantity, "amount": PRODUCTS[name][0] * quantity}
            for name, quantity in mine.items.items()
        ]
        return render_template("cart.html", rows=rows, bill=bill(mine))

    @app.post("/cart/coupon")
    @login_required
    def coupon():
        mine = carts[session["user_id"]]
        if not mine.items or request.form.get("code", "").strip() != COUPON:
            flash("사용할 수 없는 쿠폰입니다.", "error")
        elif mine.coupons and Bug.COUPON_STACKS not in active_bugs:
            flash("이미 쿠폰을 적용했습니다.", "error")
        else:
            mine.coupons += 1
            flash("쿠폰을 적용했습니다.", "success")
        return redirect(url_for("cart"))

    @app.post("/cart/order")
    @login_required
    def order():
        user_id = session["user_id"]
        mine = carts[user_id]
        if not mine.items:
            flash("장바구니가 비어 있습니다.", "error")
            return redirect(url_for("cart"))
        # 담은 뒤에 다른 회원이 먼저 주문했을 수 있다.
        if any(quantity > stock[name] for name, quantity in mine.items.items()):
            flash("재고가 부족합니다.", "error")
            return redirect(url_for("cart"))
        for name, quantity in mine.items.items():
            stock[name] -= quantity
        orders.append(Order(len(orders) + 1, user_id, mine.items, bill(mine)["total"]))
        carts[user_id] = Cart()
        flash("주문했습니다.", "success")
        return redirect(url_for("my_orders"))

    @app.get("/orders")
    @login_required
    def my_orders():
        mine = [o for o in reversed(orders) if o.user_id == session["user_id"]]
        return render_template("orders.html", mine=mine)

    @app.post("/orders/<int:number>/cancel")
    @login_required
    def cancel(number: int):
        for o in orders:
            if o.number == number and o.user_id == session["user_id"] and not o.cancelled:
                o.cancelled = True
                if Bug.CANCEL_KEEPS_STOCK not in active_bugs:
                    for name, quantity in o.items.items():
                        stock[name] += quantity
                flash("주문을 취소했습니다.", "success")
                break
        else:
            flash("취소할 수 없는 주문입니다.", "error")
        return redirect(url_for("my_orders"))

    return app


def running_app(bugs: Iterable[Bug] = ()) -> AbstractContextManager[str]:
    """새 상태의 앱을 띄우고 주소를 돌려준다."""
    return serve(create_app(bugs))
