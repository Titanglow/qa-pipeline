"""external/ 서브모듈의 1·2·3호를 import할 수 있게 한다."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCES = {
    "srs-qa-agent": "src",
    "web-test-agent": ".",
    "test-failure-triage": ".",
}


def enable() -> None:
    for repo, source in SOURCES.items():
        path = ROOT / "external" / repo / source
        if not path.is_dir() or not any(path.iterdir()):
            raise RuntimeError(f"external/{repo}가 비어 있습니다. git submodule update --init 을 실행하세요.")
        if str(path) not in sys.path:
            sys.path.insert(0, str(path))
