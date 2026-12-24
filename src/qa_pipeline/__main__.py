"""python -m qa_pipeline [SRS 파일] [--app library|rooms] [--mode mock|ollama] [--model 이름]"""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from . import runner
from .stages import Settings
from .targets import TARGETS


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="qa_pipeline", description="SRS에서 TC 생성, 실행, 실패 분류, 리포트까지 한 번에 돌린다"
    )
    parser.add_argument("srs", type=Path, nargs="?", help="기본값은 고른 앱의 SRS")
    parser.add_argument("--app", choices=list(TARGETS), default=Settings.app, help="테스트할 앱")
    parser.add_argument("--mode", choices=["mock", "ollama"], default="mock")
    parser.add_argument("--model", help="Ollama 모델 이름 (--mode ollama일 때 필요)")
    parser.add_argument("--ollama-url", default=Settings.ollama_url)
    parser.add_argument("--output", type=Path, default=Path("runs"))
    args = parser.parse_args(argv)
    srs = args.srs or TARGETS[args.app].srs
    if not srs.is_file():
        parser.error(f"SRS 파일이 없습니다: {srs}")
    if (args.mode == "ollama") != bool(args.model):
        parser.error("--model은 --mode ollama와 함께 써야 합니다")

    # Windows에서 출력을 파일로 돌리면 한글이 깨질 수 있다.
    sys.stdout.reconfigure(encoding="utf-8")
    # Ollama는 몇 분씩 걸리므로 1호와 각 단계의 진행 상황을 보여 준다.
    logging.basicConfig(level=logging.INFO, format="  %(message)s", stream=sys.stdout)
    for noisy in ("httpx", "httpcore"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    settings = Settings(args.mode, args.model, args.ollama_url, args.app)
    folder, report = runner.run(srs, args.output, settings)
    if report.bugs is not None:
        print(f"심은 버그 {len(report.bugs)}개 중 {sum(b.detected for b in report.bugs)}개를 잡았습니다")
    print(f"리포트: {folder / 'report.md'}")
    return 1 if report.status == "failed" else 0


if __name__ == "__main__":
    raise SystemExit(main())
