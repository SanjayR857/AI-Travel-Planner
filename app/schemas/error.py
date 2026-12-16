from datetime import datetime, timezone
from typing import Optional, Union
from pydantic import BaseModel, Field


class Error(BaseModel):
    error_code: Union[str, int] = Field(..., description="Error code representing the type of error")
    error_message: str = Field(..., min_length=1, max_length=500, description="Detailed error message describing the error")
    component: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100,
        description="Optional source or context of the error",
    )
    retryable: bool = Field(default=False, description="Indicates if the operation can be retried in case of an error")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp of the error occurrence in ISO 8601 format",
    )
