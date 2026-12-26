"""테스트 대상이 되는 가짜 택배 접수 웹앱. 회원과 받는 사람은 모두 지어낸 데이터다."""

from .app import ALL_BUGS, create_app, running_app

__all__ = ["ALL_BUGS", "create_app", "running_app"]
