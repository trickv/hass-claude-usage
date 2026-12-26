"""Extra usage parsing, including the null-utilization fallback."""

import importlib.util
import sys
from pathlib import Path
from unittest.mock import MagicMock

COMPONENT_DIR = Path(__file__).parent.parent / "custom_components" / "hass_claude_usage"


class _Generic:
    """Stands in for Home Assistant generic base classes such as DataUpdateCoordinator."""

    def __class_getitem__(cls, _item):
        return cls


def _load_integration():
    try:
        from custom_components import hass_claude_usage

        return hass_claude_usage
    except ImportError:
        pass
    # Without Home Assistant installed, stub its imports so the parser still loads.
    stubs = {
        name: MagicMock()
        for name in (
            "aiohttp",
            "homeassistant",
            "homeassistant.config_entries",
            "homeassistant.const",
            "homeassistant.core",
            "homeassistant.exceptions",
            "homeassistant.helpers",
            "homeassistant.helpers.aiohttp_client",
            "homeassistant.helpers.update_coordinator",
            "homeassistant.util",
        )
    }
    stubs["homeassistant.config_entries"].ConfigEntry = _Generic
    stubs["homeassistant.helpers.update_coordinator"].DataUpdateCoordinator = _Generic
    sys.modules.update({k: v for k, v in stubs.items() if k not in sys.modules})

    spec = importlib.util.spec_from_file_location(
        "hass_claude_usage",
        COMPONENT_DIR / "__init__.py",
        submodule_search_locations=[str(COMPONENT_DIR)],
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules["hass_claude_usage"] = module
    spec.loader.exec_module(module)
    return module


parse = _load_integration()._parse_usage


def test_extra_usage_uses_api_utilization():
    data = parse(
        {"extra_usage": {"is_enabled": True, "utilization": 23.4, "used_credits": 2340, "monthly_limit": 10000}}
    )
    assert data["extra_usage_percent"] == 23.4
    assert data["extra_usage_credits"] == 23.4
    assert data["extra_usage_limit"] == 100.0


def test_extra_usage_null_utilization_is_derived():
    data = parse(
        {"extra_usage": {"is_enabled": True, "utilization": None, "used_credits": 0, "monthly_limit": 10000}}
    )
    assert data["extra_usage_percent"] == 0.0
    assert data["extra_usage_credits"] == 0.0


def test_extra_usage_null_utilization_without_limit_stays_none():
    data = parse({"extra_usage": {"is_enabled": True, "utilization": None, "used_credits": 500}})
    assert data["extra_usage_percent"] is None


def test_spend_null_percent_is_derived():
    data = parse(
        {
            "spend": {
                "enabled": True,
                "percent": None,
                "used": {"amount_minor": 2500, "currency": "USD", "exponent": 2},
                "limit": {"amount_minor": 10000, "currency": "USD", "exponent": 2},
            }
        }
    )
    assert data["extra_usage_percent"] == 25.0
    assert data["extra_usage_credits"] == 25.0
    assert data["extra_usage_limit"] == 100.0


def test_spend_without_limit_stays_none():
    data = parse(
        {
            "spend": {
                "enabled": True,
                "percent": None,
                "used": {"amount_minor": 2500, "currency": "USD", "exponent": 2},
                "limit": None,
            }
        }
    )
    assert data["extra_usage_percent"] is None
    assert data["extra_usage_limit"] is None
