"""테스트 대상이 되는 가짜 회의실 예약 웹앱. 회원과 회의실은 모두 지어낸 데이터다."""

from .app import ALL_BUGS, create_app, running_app

__all__ = ["ALL_BUGS", "create_app", "running_app"]
