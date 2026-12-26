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

    MAX_HOURS_REJECTED = "BUG-01"
    LIMIT_COUNTS_EVERYONE = "BUG-02"
    PRIORITY_IGNORED = "BUG-03"
    FILTER_HIDES_DONE = "BUG-04"
    PROGRESS_ROUNDED = "BUG-05"


ALL_BUGS = frozenset(Bug)

USERS = {"plan1": ("todo1234", "문가람"), "plan2": ("work5678", "배온유")}  # 아이디 -> 비밀번호, 이름
MEMBERS = ("문가람", "배온유", "서단비")
PRIORITIES = ("높음", "보통", "낮음")
MAX_HOURS = 8
MAX_DOING = 2
WAITING, DOING, DONE = "대기", "진행 중", "완료"


@dataclass
class Task:
    number: int
    title: str
    assignee: str
    priority: str
    hours: int
    status: str = WAITING


def create_app(bugs: Iterable[Bug] = ()) -> Flask:
    """할 일 목록은 앱 인스턴스마다 빈 상태로 시작한다. 팀원 모두가 같은 목록을 본다."""
    active_bugs = frozenset(bugs)
    tasks: list[Task] = []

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

    @app.context_processor
    def inject():
        user = USERS.get(session.get("user_id"))
        return {"user_name": user[1] if user else None, "members": MEMBERS}

    @app.get("/")
    def index():
        return redirect(url_for("new_task"))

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
        return redirect(url_for("new_task"))

    @app.post("/logout")
    def logout():
        session.clear()
        return redirect(url_for("login"))

    @app.route("/new", methods=["GET", "POST"])
    @login_required
    def new_task():
        form = {"title": "", "assignee": "", "priority": "보통", "hours": ""}
        if request.method == "POST":
            form = {name: request.form.get(name, "").strip() for name in form}
            hours = int(form["hours"]) if form["hours"].isdecimal() else 0
            too_long = hours >= MAX_HOURS if Bug.MAX_HOURS_REJECTED in active_bugs else hours > MAX_HOURS
            if not form["title"]:
                flash("제목을 입력하세요.", "error")
            elif form["assignee"] not in MEMBERS:
                flash("담당자를 선택하세요.", "error")
            elif form["priority"] not in PRIORITIES:
                flash("중요도를 선택하세요.", "error")
            elif hours < 1 or too_long:
                flash("예상 시간은 1시간부터 8시간까지 입력할 수 있습니다.", "error")
            else:
                tasks.append(Task(len(tasks) + 1, form["title"], form["assignee"], form["priority"], hours))
                flash("할 일을 등록했습니다.", "success")
                return redirect(url_for("task_list"))
        return render_template("new.html", priorities=PRIORITIES, form=form)

    @app.get("/tasks")
    @login_required
    def task_list():
        member = request.args.get("member", "")
        shown = [t for t in tasks if member in ("", t.assignee)]
        if member and Bug.FILTER_HIDES_DONE in active_bugs:
            shown = [t for t in shown if t.status != DONE]
        if Bug.PRIORITY_IGNORED not in active_bugs:
            shown.sort(key=lambda t: PRIORITIES.index(t.priority))  # 중요도가 같으면 등록한 순서
        done = sum(t.status == DONE for t in tasks)
        percent = done * 100 / len(tasks) if tasks else 0
        progress = round(percent) if Bug.PROGRESS_ROUNDED in active_bugs else int(percent)
        return render_template("tasks.html", shown=shown, member=member, progress=progress)

    @app.post("/tasks/<int:number>/advance")
    @login_required
    def advance(number: int):
        task = next((t for t in tasks if t.number == number), None)
        if task is None or task.status == DONE:
            flash("상태를 바꿀 수 없는 할 일입니다.", "error")
        elif task.status == DOING:
            task.status = DONE
            flash("할 일을 완료했습니다.", "success")
        else:
            everyone = Bug.LIMIT_COUNTS_EVERYONE in active_bugs
            doing = [t for t in tasks if t.status == DOING and (everyone or t.assignee == task.assignee)]
            if len(doing) >= MAX_DOING:
                flash("진행 중인 할 일은 담당자마다 2개까지입니다.", "error")
            else:
                task.status = DOING
                flash("할 일을 시작했습니다.", "success")
        return redirect(url_for("task_list"))

    return app


def running_app(bugs: Iterable[Bug] = ()) -> AbstractContextManager[str]:
    """새 상태의 앱을 띄우고 주소를 돌려준다."""
    return serve(create_app(bugs))
