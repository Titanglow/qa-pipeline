"""python -m qa_pipeline.retriage 실행폴더... [--mode mock|ollama] [--model 이름]

지난 실행의 테스트 코드와 로그는 그대로 두고 2호의 분류만 다시 한다. 2호를 고친 효과를 같은 입력으로 잰다.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

from . import stages
from .contracts import ExecutionData, ExecutionResult, GenerationResult, TriageData
from .report import LABEL_NAMES
from .stages import Settings


def score(executions: ExecutionData, triages: TriageData) -> dict[str, Counter]:
    """정답이 확실한 실패만 센다. 정상 앱에는 버그가 없으므로 거기서 난 실패는 테스트 문제다."""
    real = {e.tc_id for e in executions.executions if e.caused_by}
    outcomes = {e.tc_id: e.normal.outcome.value for e in executions.executions}
    counts = {"fail": Counter(), "error": Counter(), "bug": Counter()}
    for t in triages.triages:
        if t.app == "normal":
            counts[outcomes[t.tc_id]][t.label] += 1
        elif t.tc_id in real:
            counts["bug"][t.label] += 1
    return counts


def bugs_kept(executions: ExecutionData, triages: TriageData) -> tuple[set[str], set[str]]:
    """(결함으로 분류돼 남은 버그, 테스트가 드러낸 버그 전체)"""
    defects = {t.tc_id for t in triages.triages if t.app == "buggy" and t.label == "product_defect"}
    revealed = {bug for e in executions.executions for bug in e.caused_by}
    return {b for e in executions.executions if e.tc_id in defects for b in e.caused_by}, revealed


def retriage(source: Path, output: Path, settings: Settings) -> tuple[ExecutionData, TriageData]:
    generated = _load(GenerationResult, source / "01_testcases.json")
    executed = _load(ExecutionResult, source / "02_execution.json")
    folder = output / source.name
    folder.mkdir(parents=True)
    for name in ("01_testcases.json", "02_execution.json"):
        shutil.copyfile(source / name, folder / name)
    shutil.copytree(source / "02_generated", folder / "02_generated")
    triages, _, _ = stages.triage_failures(folder, generated.data, executed.data, settings)
    (folder / "03_triage_data.json").write_text(triages.model_dump_json(indent=2) + "\n", encoding="utf-8")
    return executed.data, triages


def _load(model, path: Path):
    return model.model_validate_json(path.read_text(encoding="utf-8"))


def _row(name: str, counts: Counter) -> str:
    detail = ", ".join(f"{LABEL_NAMES[label]} {n}" for label, n in counts.most_common())
    return f"{name} {counts.total()}건: {detail or '-'}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="qa_pipeline.retriage", description="지난 실행의 실패를 다시 분류한다")
    parser.add_argument("folders", type=Path, nargs="+", help="run_* 폴더, 또는 그 폴더들이 든 폴더")
    parser.add_argument("--mode", choices=["mock", "ollama"], default="mock")
    parser.add_argument("--model")
    parser.add_argument("--ollama-url", default=Settings.ollama_url)
    parser.add_argument("--output", type=Path, default=Path("runs"))
    args = parser.parse_args(argv)
    if (args.mode == "ollama") != bool(args.model):
        parser.error("--model은 --mode ollama와 함께 써야 합니다")
    sources = [p.parent for f in args.folders for p in sorted(f.rglob("02_execution.json"))]
    if not sources:
        parser.error("02_execution.json이 있는 실행 폴더가 없습니다")
    sys.stdout.reconfigure(encoding="utf-8")

    settings = Settings(args.mode, args.model, args.ollama_url)
    output = args.output / datetime.now().strftime("retriage_%Y%m%d_%H%M%S")
    totals = {"fail": Counter(), "error": Counter(), "bug": Counter()}
    kept = revealed = 0
    started = time.monotonic()
    for source in sources:
        print(f"[{source.name}] 분류 중...", flush=True)
        executions, triages = retriage(source, output, settings)
        for key, counts in score(executions, triages).items():
            totals[key] += counts
        found, all_bugs = bugs_kept(executions, triages)
        kept, revealed = kept + len(found), revealed + len(all_bugs)

    lines = [
        _row("정상 앱 FAIL(오신고)", totals["fail"]),
        _row("정상 앱 실행 오류", totals["error"]),
        _row("진짜 버그를 드러낸 FAIL", totals["bug"]),
        f"결함으로 남은 버그: {kept}/{revealed} (실행 {len(sources)}번 합계)",
        f"소요 시간: {time.monotonic() - started:.0f}초",
    ]
    summary = {"mode": args.mode, "model": args.model, "runs": [s.name for s in sources], "counts": totals}
    (output / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output / "summary.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"결과 폴더: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
