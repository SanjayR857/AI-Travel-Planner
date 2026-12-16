from datetime import datetime, timezone
import pytest
from pydantic import ValidationError

from app.schemas.weather.current_weather import CurrentWeather
from app.schemas.weather.location import Location


def _make_location(**overrides) -> Location:
    payload = {
        "name": "Paris",
        "country": "France",
        "country_code": "FR",
        "latitude": 48.8566,
        "longitude": 2.3522,
        "timezone": "Europe/Paris",
    }
    payload.update(overrides)
    return Location(**payload)


def _make_current_weather(**overrides) -> CurrentWeather:
    payload = {
        "location": _make_location(),
        "temperature": 14.5,
        "feels_like": 13.0,
        "humidity": 68.0,
        "wind_speed": 12.4,
        "wind_direction": 180.0,
        "precipitation": 0.0,
        "cloud_cover": 25.0,
        "weather_description": "Partly cloudy",
        "weather_timestamp": "2026-12-16T15:00:00Z",
        "data_source": "open-meteo",
    }
    payload.update(overrides)
    return CurrentWeather(**payload)


class TestLocation:
    def test_valid_minimal_location_defaults(self):
        loc = _make_location()
        assert loc.location_id is None
        assert loc.state is None
        assert loc.country_code == "FR"

    @pytest.mark.parametrize(
        ("lat", "lon"),
        [(-90.0, -180.0), (90.0, 180.0), (0.0, 0.0)],
    )
    def test_coordinate_boundaries_valid(self, lat: float, lon: float):
        loc = _make_location(latitude=lat, longitude=lon)
        assert loc.latitude == lat
        assert loc.longitude == lon

    @pytest.mark.parametrize("bad_lat", [-90.1, 90.1])
    def test_invalid_latitude_raises(self, bad_lat: float):
        with pytest.raises(ValidationError):
            _make_location(latitude=bad_lat)

    @pytest.mark.parametrize("bad_lon", [-180.1, 180.1])
    def test_invalid_longitude_raises(self, bad_lon: float):
        with pytest.raises(ValidationError):
            _make_location(longitude=bad_lon)

    @pytest.mark.parametrize("bad_code", ["fr", "F", "FRA", "12", ""])
    def test_invalid_country_code_raises(self, bad_code: str):
        with pytest.raises(ValidationError):
            _make_location(country_code=bad_code)

    @pytest.mark.parametrize("field", ["name", "country", "timezone", "state", "location_id"])
    def test_empty_strings_raise(self, field: str):
        with pytest.raises(ValidationError):
            _make_location(**{field: ""})


class TestCurrentWeather:
    def test_valid_current_weather_and_defaults(self):
        cw = _make_current_weather()
        assert cw.weather_code is None
        assert cw.is_day is None
        assert isinstance(cw.weather_timestamp, datetime)
        assert cw.retrieval_timestamp.tzinfo == timezone.utc

    @pytest.mark.parametrize(
        ("field", "bad_value"),
        [
            ("temperature", -100.1),
            ("temperature", 70.1),
            ("feels_like", -100.1),
            ("feels_like", 70.1),
            ("humidity", -0.1),
            ("humidity", 100.1),
            ("cloud_cover", -1.0),
            ("cloud_cover", 101.0),
            ("wind_speed", -0.1),
            ("wind_direction", -1.0),
            ("wind_direction", 360.1),
            ("precipitation", -0.1),
            ("weather_code", -1),
            ("weather_code", 100),
            ("weather_description", ""),
            ("data_source", ""),
        ],
    )
    def test_out_of_bounds_fields_raise(self, field: str, bad_value):
        with pytest.raises(ValidationError):
            _make_current_weather(**{field: bad_value})

    def test_invalid_weather_timestamp_raises(self):
        with pytest.raises(ValidationError):
            _make_current_weather(weather_timestamp="not-a-timestamp")
