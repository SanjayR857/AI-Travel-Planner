from datetime import datetime, timezone
from enum import Enum
from typing import Any, Optional
from pydantic import BaseModel, Field
from app.schemas.error import Error


class ToolStatus(str, Enum):
    SUCCESS = "success"
    PARTIAL_SUCCESS = "partial_success"
    CLARIFICATION_REQUIRED = "clarification_required"
    FAILED = "failed"


class ToolResponse(BaseModel):
    tool_name: str = Field(..., min_length=1, max_length=100, description="Name of the tool that produced the response")
    tool_call_id: str = Field(..., min_length=1, description="Unique identifier for the tool call")
    status: ToolStatus = Field(..., description="Status of the tool response")
    data: Optional[dict[str, Any]] = Field(default=None, description="Data returned by the tool")
    data_reference: Optional[str] = Field(default=None, description="Reference to the data source or context")
    error: Optional[Error] = Field(default=None, description="Error details if the tool response indicates a failure")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp of the tool response in ISO 8601 format",
    )
