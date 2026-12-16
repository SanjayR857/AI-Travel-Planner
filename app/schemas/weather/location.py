from typing import Optional
from pydantic import BaseModel, Field


class Location(BaseModel):
    location_id: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=64,
        description="Unique identifier for the location",
    )
    name: str = Field(..., min_length=1, max_length=120, description="Name of the location")
    country: str = Field(..., min_length=1, max_length=100, description="Country where the location is situated")
    country_code: str = Field(
        ...,
        min_length=2,
        max_length=2,
        pattern=r"^[A-Z]{2}$",
        description="ISO 3166-1 alpha-2 country code",
    )
    state: Optional[str] = Field(default=None, min_length=1, max_length=100, description="State or province")

    latitude: float = Field(..., ge=-90.0, le=90.0, description="Latitude of the location")
    longitude: float = Field(..., ge=-180.0, le=180.0, description="Longitude of the location")
    timezone: str = Field(..., min_length=1, max_length=64, description="IANA timezone of the location")
