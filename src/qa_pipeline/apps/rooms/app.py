from __future__ import annotations

import os
import threading
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from enum import Enum
from functools import wraps

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.serving import WSGIRequestHandler, make_server

HOST = "127.0.0.1"


class Bug(str, Enum):
    """일부러 심는 버그. 화면에는 버그 버전이라는 표시를 하지 않는다."""

    EXACT_CAPACITY_HIDDEN = "BUG-01"
    EMPTY_TIME_RANGE_ACCEPTED = "BUG-02"
    CAPACITY_IGNORED = "BUG-03"
    PARTIAL_OVERLAP_ACCEPTED = "BUG-04"
    CANCELLED_TIME_STILL_TAKEN = "BUG-05"


ALL_BUGS = frozenset(Bug)

USERS = {"staff1": ("meet1234", "정하늘"), "staff2": ("plan5678", "최가온")}  # 아이디 -> 비밀번호, 이름
ROOMS = {"새벽": 4, "노을": 6, "바다": 10, "숲": 20}  # 이름 -> 수용 인원
HOURS = range(9, 19)


@dataclass
class Reservation:
    number: int
    user_id: str
    room: str
    start: int
    end: int
    people: int
    cancelled: bool = False

    @property
    def time(self) -> str:
        return f"{self.start:02}:00~{self.end:02}:00"


def _number(name: str) -> int:
    """숫자가 아니면 0. 0은 어떤 칸에서도 올바른 값이 아니다."""
    value = request.values.get(name, "").strip()
    return int(value) if value.isdecimal() else 0


def create_app(bugs: Iterable[Bug] = ()) -> Flask:
    """예약은 앱 인스턴스마다 빈 상태로 시작한다."""
    active_bugs = frozenset(bugs)
    reservations: list[Reservation] = []

    app = Flask(__name__)
    app.secret_key = os.urandom(32)

    def login_required(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            if session.get("user_id") not in USERS:
                flash("로그인이 필요합니다.", "error")
                return redirect(url_for("login"))
            return view(*args, **kwargs)

        return wrapper

    def taken(room: str) -> list[Reservation]:
        """회의실의 시간을 차지하고 있는 예약."""
        keep_cancelled = Bug.CANCELLED_TIME_STILL_TAKEN in active_bugs
        found = [r for r in reservations if r.room == room and (keep_cancelled or not r.cancelled)]
        return sorted(found, key=lambda r: r.start)

    def fits(capacity: int, people: int) -> bool:
        if Bug.EXACT_CAPACITY_HIDDEN in active_bugs and people:
            return capacity > people
        return capacity >= people

    def problem_with(room: str, start: int, end: int, people: int) -> str | None:
        if room not in ROOMS or start not in HOURS or end not in HOURS:
            return "회의실과 시간을 선택하세요."
        if end < start or (end == start and Bug.EMPTY_TIME_RANGE_ACCEPTED not in active_bugs):
            return "종료 시간은 시작 시간보다 늦어야 합니다."
        if people < 1:
            return "참석 인원은 1명 이상이어야 합니다."
        if people > ROOMS[room] and Bug.CAPACITY_IGNORED not in active_bugs:
            return "수용 인원을 초과했습니다."
        for other in taken(room):
            if Bug.PARTIAL_OVERLAP_ACCEPTED in active_bugs:
                overlaps = start == other.start
            else:
                overlaps = start < other.end and other.start < end
            if overlaps:
                return "이미 예약된 시간입니다."
        return None

    @app.context_processor
    def inject():
        user = USERS.get(session.get("user_id"))
        return {"user_name": user[1] if user else None}

    @app.get("/")
    def index():
        return redirect(url_for("rooms"))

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
        return redirect(url_for("rooms"))

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.get("/rooms")
    @login_required
    def rooms():
        people = _number("people")
        found = [
            {"name": name, "capacity": capacity, "times": [r.time for r in taken(name)]}
            for name, capacity in ROOMS.items()
            if fits(capacity, people)
        ]
        return render_template("rooms.html", rooms=found, people=people or "")

    @app.route("/reserve", methods=["GET", "POST"])
    @login_required
    def reserve():
        form = {"room": "", "start": 0, "end": 0, "people": 0}
        if request.method == "POST":
            form = {
                "room": request.form.get("room", ""),
                "start": _number("start"),
                "end": _number("end"),
                "people": _number("people"),
            }
            problem = problem_with(**form)
            if problem is None:
                made = Reservation(len(reservations) + 1, session["user_id"], **form)
                reservations.append(made)
                flash(f"'{made.room}' 회의실을 {made.time}에 예약했습니다.", "success")
                return redirect(url_for("my_reservations"))
            flash(problem, "error")
        return render_template("reserve.html", rooms=ROOMS, hours=HOURS, form=form)

    @app.get("/my")
    @login_required
    def my_reservations():
        mine = [r for r in reservations if r.user_id == session["user_id"] and not r.cancelled]
        return render_template("my.html", mine=sorted(mine, key=lambda r: (r.start, r.number)))

    @app.post("/my/<int:number>/cancel")
    @login_required
    def cancel(number: int):
        for r in reservations:
            if r.number == number and r.user_id == session["user_id"] and not r.cancelled:
                r.cancelled = True
                flash(f"'{r.room}' 회의실 예약을 취소했습니다.", "success")
                break
        else:
            flash("취소할 수 없는 예약입니다.", "error")
        return redirect(url_for("my_reservations"))

    return app


class _QuietHandler(WSGIRequestHandler):
    def log_request(self, *args) -> None:
        pass


@contextmanager
def running_app(bugs: Iterable[Bug] = (), port: int = 0) -> Iterator[str]:
    """새 상태의 앱을 띄우고 주소를 돌려준다. port=0이면 빈 포트를 쓴다."""
    server = make_server(HOST, port, create_app(bugs), threaded=True, request_handler=_QuietHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://{HOST}:{server.server_port}"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
