"""테스트 대상이 되는 가짜 할 일 관리 웹앱. 팀원은 모두 지어낸 데이터다."""

from .app import ALL_BUGS, create_app, running_app

__all__ = ["ALL_BUGS", "create_app", "running_app"]
