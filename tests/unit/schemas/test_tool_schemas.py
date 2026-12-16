from datetime import timezone
import pytest
from pydantic import ValidationError

from app.schemas.error import Error
from app.schemas.tool_response import ToolResponse, ToolStatus


class TestErrorSchema:
    @pytest.mark.parametrize("code", [503, "TIMEOUT"])
    def test_valid_error_with_int_or_str_code(self, code):
        err = Error(error_code=code, error_message="Upstream service failed")
        assert err.error_code == code
        assert err.component is None
        assert err.retryable is False
        assert err.timestamp.tzinfo == timezone.utc

    def test_empty_error_message_raises(self):
        with pytest.raises(ValidationError):
            Error(error_code=500, error_message="")

    def test_empty_component_raises(self):
        with pytest.raises(ValidationError):
            Error(error_code=500, error_message="Failed", component="")


class TestToolResponseSchema:
    @pytest.mark.parametrize(
        "status",
        [
            ToolStatus.SUCCESS,
            ToolStatus.PARTIAL_SUCCESS,
            ToolStatus.CLARIFICATION_REQUIRED,
            ToolStatus.FAILED,
            "success",
            "partial_success",
            "clarification_required",
            "failed",
        ],
    )
    def test_valid_statuses(self, status):
        tr = ToolResponse(
            tool_name="get_weather",
            tool_call_id="call_123",
            status=status,
        )
        assert isinstance(tr.status, ToolStatus)
        assert tr.timestamp.tzinfo == timezone.utc

    def test_failed_response_with_error(self):
        err = Error(error_code="API_TIMEOUT", error_message="Open-Meteo timed out", retryable=True)
        tr = ToolResponse(
            tool_name="get_weather",
            tool_call_id="call_456",
            status=ToolStatus.FAILED,
            error=err,
        )
        assert tr.data is None
        assert tr.error is not None
        assert tr.error.retryable is True

    def test_invalid_status_raises(self):
        with pytest.raises(ValidationError):
            ToolResponse(
                tool_name="get_weather",
                tool_call_id="call_789",
                status="unknown",
            )

    @pytest.mark.parametrize("field", ["tool_name", "tool_call_id"])
    def test_empty_required_identifiers_raise(self, field: str):
        payload = {
            "tool_name": "get_weather",
            "tool_call_id": "call_123",
            "status": ToolStatus.SUCCESS,
        }
        payload[field] = ""
        with pytest.raises(ValidationError):
            ToolResponse(**payload)
