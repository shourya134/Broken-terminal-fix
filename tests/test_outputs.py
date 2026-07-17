import json
from pathlib import Path
from pydantic import BaseModel, Field, field_validator


class LogReport(BaseModel):
    """
    Schema for validating access log analysis reports.

    This model enforces the structure and constraints of log analysis output,
    ensuring data integrity for downstream processing.

    Attributes:
        total_requests: Positive integer count of all HTTP requests in the log.
        unique_ips: Positive integer count of distinct client IP addresses.
        top_path: Most frequently accessed resource path, must start with /.
    """

    total_requests: int = Field(gt=0, description="Total number of requests")
    unique_ips: int = Field(gt=0, description="Count of unique client IPs")
    top_path: str = Field(description="Most frequently accessed path")

    @field_validator("unique_ips")
    @classmethod
    def validate_unique_ips(cls, v, info):
        """Ensure unique IP count does not exceed total request count."""
        if "total_requests" in info.data and v > info.data["total_requests"]:
            raise ValueError("unique_ips cannot exceed total_requests")
        return v

    @field_validator("top_path")
    @classmethod
    def validate_top_path(cls, v):
        """Ensure top_path follows HTTP resource path conventions."""
        if not v.startswith("/"):
            raise ValueError("top_path must be a valid HTTP path starting with /")
        return v


def test_report_exists():
    """
    Verify that the analysis output file was generated.

    Checks that the report file exists at the expected container path,
    confirming that the log analysis task completed successfully.

    Raises:
        AssertionError: If report.json does not exist.
    """
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """
    Verify that the report file contains data.

    Ensures the generated report is not empty, indicating that the analysis
    produced meaningful output.

    Raises:
        AssertionError: If report.json is empty.
    """
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"


def test_report_valid_schema():
    """
    Validate report structure and field constraints.

    Parses the JSON report and enforces schema validation using Pydantic,
    ensuring all required fields are present with correct types and values
    that satisfy defined constraints.

    Raises:
        ValidationError: If report does not conform to LogReport schema.
    """
    report_path = Path("/app/report.json")
    with open(report_path) as f:
        data = json.load(f)

    LogReport(**data)


def test_report_correct_values():
    """
    Verify correctness of calculated statistics from the access log.

    Confirms that the analysis correctly counted all requests, unique IPs,
    and identified the most popular resource path from the test access log.

    Raises:
        AssertionError: If any statistic does not match expected values.
    """
    report_path = Path("/app/report.json")
    with open(report_path) as f:
        data = json.load(f)

    report = LogReport(**data)
    assert report.total_requests == 6, "Expected 6 total requests in the log"
    assert report.unique_ips == 3, "Expected 3 unique IPs in the log"
    assert report.top_path == "/index.html", "Expected /index.html as the most popular path"
