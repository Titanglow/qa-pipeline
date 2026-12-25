"""단계 사이에 넘기는 JSON 형식. 설명은 docs/json-format.md."""

from __future__ import annotations

from enum import Enum
from typing import Generic, Literal, TypeVar

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, model_validator

SCHEMA_VERSION = "1.0"


class Strict(BaseModel):
    # 오타나 형식 변경이 조용히 지나가지 않게 모르는 항목은 거부한다.
    model_config = ConfigDict(extra="forbid")


class Stage(str, Enum):
    TC_GENERATION = "tc_generation"  # 1호
    TEST_EXECUTION = "test_execution"  # 3호
    FAILURE_TRIAGE = "failure_triage"  # 2호


class Status(str, Enum):
    OK = "ok"
    PARTIAL = "partial"  # 일부 항목만 실패. 다음 단계는 계속 진행한다.
    FAILED = "failed"  # 단계 자체가 멈춤
    SKIPPED = "skipped"  # 앞 단계가 멈춰서 실행하지 않음


class Tool(Strict):
    repo: str
    commit: str
    mode: Literal["mock", "ollama"]
    model: str | None = None  # mock이면 null


class Issue(Strict):
    """단계는 끝났지만 사람이 봐야 하는 일."""

    target: str = ""
    kind: str
    message: str


T = TypeVar("T", bound=BaseModel)


class StageResult(Strict, Generic[T]):
    """모든 단계가 함께 쓰는 겉틀. 단계마다 data의 모양만 다르다."""

    schema_version: Literal["1.0"] = SCHEMA_VERSION
    run_id: str = Field(pattern=r"^run_\d{8}_\d{6}$")
    stage: Stage
    status: Status
    started_at: AwareDatetime | None = None
    elapsed_sec: float = Field(0, ge=0)
    tool: Tool
    error: str | None = None
    skipped_because: Stage | None = None
    issues: list[Issue] = []
    data: T | None = None

    @model_validator(mode="after")
    def _no_fake_results(self):
        finished = self.status in (Status.OK, Status.PARTIAL)
        if finished != (self.data is not None):
            raise ValueError("data는 ok·partial일 때만, 그리고 반드시 있어야 한다")
        if (self.status is Status.FAILED) != (self.error is not None):
            raise ValueError("error는 failed일 때만, 그리고 반드시 있어야 한다")
        if (self.status is Status.SKIPPED) != (self.skipped_because is not None):
            raise ValueError("skipped_because는 skipped일 때만, 그리고 반드시 있어야 한다")
        if (self.status is Status.SKIPPED) != (self.started_at is None):
            raise ValueError("started_at은 실행한 단계에만, 그리고 반드시 있어야 한다")
        return self


# 1호: TC 생성


class Requirement(Strict):
    id: str
    title: str
    description: str
    type: Literal["functional", "non_functional"]
    priority: Literal["High", "Medium", "Low"]
    testable: bool


class TestCase(Strict):
    __test__ = False  # pytest가 테스트 클래스로 착각하지 않게 한다.

    tc_id: str
    req_ids: list[str] = Field(min_length=1)
    title: str
    precondition: str  # 1호가 비워 두면 "" 그대로 둔다. 3호용 값은 어댑터가 채운다.
    steps: list[str] = Field(min_length=1)
    expected: str
    priority: Literal["High", "Medium", "Low"]
    test_type: Literal["positive", "negative", "boundary", "non_functional"]


class TestCaseData(Strict):
    __test__ = False

    srs_file: str
    requirements: list[Requirement]
    testcases: list[TestCase]


# 3호: Playwright 코드 생성·실행


class Outcome(str, Enum):
    PASS = "pass"
    FAIL = "fail"  # 화면이 기대결과와 다름
    ERROR = "error"  # 코드가 끝까지 돌지 못함. 앱의 합격·불합격을 알 수 없다.
    NOT_GENERATED = "not_generated"  # 실행할 코드를 만들지 못함


class Run(Strict):
    outcome: Outcome
    error_type: str | None = None  # 예: AssertionError. 2호 분류에 필요하다.
    log: str = ""

    @model_validator(mode="after")
    def _error_type_matches(self):
        if self.outcome is Outcome.FAIL and self.error_type != "AssertionError":
            raise ValueError("fail의 error_type은 AssertionError여야 한다")
        if self.outcome in (Outcome.PASS, Outcome.NOT_GENERATED) and self.error_type:
            raise ValueError("실행 중 오류가 없었으면 error_type은 null이어야 한다")
        return self


class Execution(Strict):
    tc_id: str
    code_file: str | None  # 실행 폴더 기준 경로. 코드가 없으면 null
    attempts: int = Field(ge=0)
    normal: Run  # 버그 없는 앱. 테스트가 멀쩡한지 확인하는 기준
    buggy: Run  # 버그를 심은 앱. 테스트 대상
    # buggy가 fail일 때, 버그를 하나씩만 켠 앱에서도 fail인 버그. 채점에만 쓴다.
    caused_by: list[str] = []


class ExecutionData(Strict):
    executions: list[Execution]


# 2호: 실패 로그 분류


class DefectReport(Strict):
    title: str
    cause_summary: str
    suspected_location: str


class Triage(Strict):
    tc_id: str
    app: Literal["normal", "buggy"]
    label: Literal["product_defect", "test_defect", "environment", "flaky", "unknown", "llm_error"]
    classifier: Literal["rule", "llm"]
    reason: str
    evidence: list[str]
    defect_report: DefectReport | None = None  # mock에서는 내용이 의미 없으므로 null


class TriageData(Strict):
    triages: list[Triage]


# 통합 리포트


class StageSummary(Strict):
    stage: Stage
    status: Status
    elapsed_sec: float
    mode: Literal["mock", "ollama"]
    message: str = ""  # failed·skipped 이유


class BugResult(Strict):
    bug_id: str
    description: str
    detected: bool
    detected_by: list[str]  # TC ID


class PipelineReport(Strict):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    run_id: str = Field(pattern=r"^run_\d{8}_\d{6}$")
    app: str
    status: Literal["ok", "partial", "failed"]
    stopped_at: Stage | None = None
    elapsed_sec: float
    stages: list[StageSummary]
    bugs: list[BugResult] | None  # 끝까지 돌지 못했으면 null. 0개로 적지 않는다.

    @model_validator(mode="after")
    def _stopped_run_has_no_score(self):
        stopped = self.status == "failed"
        if stopped != (self.stopped_at is not None) or stopped != (self.bugs is None):
            raise ValueError("failed일 때만 stopped_at이 있고 bugs가 null이어야 한다")
        return self


GenerationResult = StageResult[TestCaseData]
ExecutionResult = StageResult[ExecutionData]
TriageResult = StageResult[TriageData]
