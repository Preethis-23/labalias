from __future__ import annotations

import json

from labalias import LOINC_NOTICE
from labalias.cli import main


def test_cli_maps_a_name(capsys) -> None:
    assert main(["S. Creatinine", "1.1", "mg/dL"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["loinc_code"] == "2160-0"
    assert out["value"] == 1.1


def test_cli_exit_code_is_1_when_review_is_needed(capsys) -> None:
    assert main(["DLC"]) == 1
    assert json.loads(capsys.readouterr().out)["needs_review"] is True


def test_cli_list(capsys) -> None:
    assert main(["--list"]) == 0
    assert len(json.loads(capsys.readouterr().out)) >= 15


def test_cli_notice(capsys) -> None:
    assert main(["--notice"]) == 0
    assert capsys.readouterr().out.strip() == LOINC_NOTICE


def test_cli_without_name_is_a_usage_error() -> None:
    assert main([]) == 2
