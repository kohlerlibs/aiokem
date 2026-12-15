from typing import Any

import pytest
import syrupy

from aiokem.message_logger import redact_fields
from tests.conftest import load_fixture_file


@pytest.mark.parametrize(
    "message_file",
    [
        "homes.json",
        "generator_data_rdc2v4.json",
        "generator_data_rdc2.json",
    ],
)
async def test_message_logger(
    message_file: str, snapshot: syrupy.SnapshotAssertion
) -> None:
    resp = load_fixture_file(message_file)
    result = redact_fields(resp)
    assert result == snapshot


def test_redact_fields_keeps_empty_values() -> None:
    message: dict[str, Any] = {
        "device": {
            "macAddress": None,
            "address2": "",
            "adminEmails": [],
            "serialNumber": "ABC123",
        }
    }
    assert redact_fields(message) == {
        "device": {
            "macAddress": None,
            "address2": "",
            "adminEmails": [],
            "serialNumber": "**redacted**",
        }
    }
