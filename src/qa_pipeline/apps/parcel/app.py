from __future__ import annotations

import os
from collections.abc import Iterable
from contextlib import AbstractContextManager
from dataclasses import dataclass
from enum import Enum
from functools import wraps

from flask import Flask, flash, redirect, render_template, request, session, url_for

from ..server import serve


class Bug(str, Enum):
    """일부러 심는 버그. 화면에는 버그 버전이라는 표시를 하지 않는다."""

    WEIGHT_BOUNDARY = "BUG-01"
    ISLAND_FEE_MISSING = "BUG-02"
    OLDEST_FIRST = "BUG-03"
    SEARCH_BY_FIRST_LETTERS = "BUG-04"
    CANCELLED_IN_TOTAL = "BUG-05"


ALL_BUGS = frozenset(Bug)

USERS = {"send1": ("post1234", "윤서진"), "send2": ("mail5678", "강이든")}  # 아이디 -> 비밀번호, 이름
REGIONS = ("서울", "부산", "제주")
FEES = ((5, 4000), (10, 6000), (20, 9000))  # 최대 무게(kg), 요금
ISLAND, ISLAND_FEE = "제주", 3000


@dataclass
class Parcel:
    number: int
    user_id: str
    recipient: str
    region: str
    weight: int
    fee: int
    cancelled: bool = False


def create_app(bugs: Iterable[Bug] = ()) -> Flask:
    """접수 내역은 앱 인스턴스마다 빈 상태로 시작한다."""
    active_bugs = frozenset(bugs)
    parcels: list[Parcel] = []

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

    def fee_for(region: str, weight: int) -> int:
        if Bug.WEIGHT_BOUNDARY in active_bugs:
            fee = next((fee for limit, fee in FEES if weight < limit), FEES[-1][1])
        else:
            fee = next(fee for limit, fee in FEES if weight <= limit)
        if region == ISLAND and Bug.ISLAND_FEE_MISSING not in active_bugs:
            fee += ISLAND_FEE
        return fee

    @app.context_processor
    def inject():
        user = USERS.get(session.get("user_id"))
        return {"user_name": user[1] if user else None}

    @app.get("/")
    def index():
        return redirect(url_for("send"))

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
        return redirect(url_for("send"))

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.route("/send", methods=["GET", "POST"])
    @login_required
    def send():
        form = {"recipient": "", "region": REGIONS[0], "weight": ""}
        if request.method == "POST":
            form = {name: request.form.get(name, "").strip() for name in form}
            weight = int(form["weight"]) if form["weight"].isdecimal() else 0
            if not form["recipient"]:
                flash("받는 사람을 입력하세요.", "error")
            elif form["region"] not in REGIONS:
                flash("지역을 선택하세요.", "error")
            elif not 1 <= weight <= FEES[-1][0]:
                flash("무게는 1kg부터 20kg까지 접수할 수 있습니다.", "error")
            else:
                fee = fee_for(form["region"], weight)
                parcels.append(
                    Parcel(len(parcels) + 1, session["user_id"], form["recipient"], form["region"], weight, fee)
                )
                flash("택배를 접수했습니다.", "success")
                return redirect(url_for("my_parcels"))
        return render_template("send.html", regions=REGIONS, form=form)

    @app.get("/parcels")
    @login_required
    def my_parcels():
        mine = [p for p in parcels if p.user_id == session["user_id"]]
        counted = [p for p in mine if Bug.CANCELLED_IN_TOTAL in active_bugs or not p.cancelled]
        name = request.args.get("name", "").strip()
        if Bug.SEARCH_BY_FIRST_LETTERS in active_bugs:
            found = [p for p in mine if p.recipient.startswith(name)]
        else:
            found = [p for p in mine if name in p.recipient]
        if Bug.OLDEST_FIRST not in active_bugs:
            found.reverse()
        return render_template(
            "parcels.html", found=found, name=name, total=sum(p.fee for p in counted)
        )

    @app.post("/parcels/<int:number>/cancel")
    @login_required
    def cancel(number: int):
        for p in parcels:
            if p.number == number and p.user_id == session["user_id"] and not p.cancelled:
                p.cancelled = True
                flash("접수를 취소했습니다.", "success")
                break
        else:
            flash("취소할 수 없는 접수입니다.", "error")
        return redirect(url_for("my_parcels"))

    return app


def running_app(bugs: Iterable[Bug] = ()) -> AbstractContextManager[str]:
    """새 상태의 앱을 띄우고 주소를 돌려준다."""
    return serve(create_app(bugs))
