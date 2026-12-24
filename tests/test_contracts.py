import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from qa_pipeline.contracts import ExecutionResult, PipelineReport, GenerationResult, TriageResult

EXAMPLES = Path(__file__).parent.parent / "examples"
MODELS = {
    "01_testcases": GenerationResult,
    "02_execution": ExecutionResult,
    "03_triage": TriageResult,
    "03_triage.skipped": TriageResult,
    "report": PipelineReport,
}


def read(name: str) -> dict:
    return json.loads((EXAMPLES / f"{name}.json").read_text(encoding="utf-8"))


def test_every_example_has_a_model():
    assert {path.stem for path in EXAMPLES.glob("*.json")} == set(MODELS)


@pytest.mark.parametrize("name", MODELS)
def test_example_round_trips(name):
    raw = read(name)
    assert json.loads(MODELS[name].model_validate(raw).model_dump_json()) == raw


def test_examples_refer_to_the_same_testcases():
    tc_ids = [tc["tc_id"] for tc in read("01_testcases")["data"]["testcases"]]
    executions = read("02_execution")["data"]["executions"]
    failed = [e["tc_id"] for e in executions if e["buggy"]["outcome"] == "fail"]
    assert [e["tc_id"] for e in executions] == tc_ids
    assert [t["tc_id"] for t in read("03_triage")["data"]["triages"]] == failed


@pytest.mark.parametrize(
    "change",
    [
        {"status": "failed"},  # 이유 없는 실패
        {"status": "failed", "error": "브라우저 없음"},  # 실패했는데 결과가 있음
        {"status": "skipped", "skipped_because": "tc_generation"},  # 건너뛰었는데 결과가 있음
        {"data": None},  # 성공인데 결과가 없음
        {"started_at": None},
        {"unknown_field": 1},
    ],
)
def test_contradicting_stage_result_is_rejected(change):
    with pytest.raises(ValidationError):
        ExecutionResult.model_validate(read("02_execution") | change)


def test_failed_stage_is_accepted():
    change = {"status": "failed", "error": "브라우저 없음", "data": None}
    ExecutionResult.model_validate(read("02_execution") | change)


def test_fail_without_error_type_is_rejected():
    raw = read("02_execution")
    raw["data"]["executions"][1]["buggy"]["error_type"] = None
    with pytest.raises(ValidationError):
        ExecutionResult.model_validate(raw)


def test_stopped_run_cannot_report_a_bug_score():
    stopped = read("report") | {"status": "failed", "stopped_at": "test_execution"}
    with pytest.raises(ValidationError):
        PipelineReport.model_validate(stopped)
    PipelineReport.model_validate(stopped | {"bugs": None})
