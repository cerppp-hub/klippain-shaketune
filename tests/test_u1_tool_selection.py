from __future__ import annotations

import importlib.util
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / 'shaketune' / 'u1_tooling.py'
SPEC = importlib.util.spec_from_file_location('u1_tooling', MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
select_tool_zero = MODULE.select_tool_zero


class Extruder:
    def __init__(self, name: str, index: int) -> None:
        self.name = name
        self.extruder_index = index

    def get_name(self) -> str:
        return self.name


class Toolhead:
    def __init__(self, extruder: Extruder) -> None:
        self.extruder = extruder
        self.wait_count = 0

    def get_extruder(self) -> Extruder:
        return self.extruder

    def wait_moves(self) -> None:
        self.wait_count += 1


class Gcode:
    def __init__(self, toolhead: Toolhead, switch_succeeds: bool = True) -> None:
        self.toolhead = toolhead
        self.switch_succeeds = switch_succeeds
        self.scripts: list[str] = []

    def run_script_from_command(self, script: str) -> None:
        self.scripts.append(script)
        if self.switch_succeeds:
            self.toolhead.extruder = Extruder('extruder', 0)


class Printer:
    def __init__(self, toolhead: Toolhead, gcode: Gcode) -> None:
        self.objects = {'toolhead': toolhead, 'gcode': gcode}

    def lookup_object(self, name: str):
        return self.objects[name]


class Gcmd:
    @staticmethod
    def error(message: str) -> RuntimeError:
        return RuntimeError(message)


def fixture(index: int, switch_succeeds: bool = True):
    name = 'extruder' if index == 0 else f'extruder{index}'
    toolhead = Toolhead(Extruder(name, index))
    gcode = Gcode(toolhead, switch_succeeds)
    return Printer(toolhead, gcode), toolhead, gcode


def test_t0_is_a_noop() -> None:
    printer, toolhead, gcode = fixture(0)
    messages: list[str] = []
    select_tool_zero(printer, Gcmd(), messages.append)
    assert gcode.scripts == []
    assert toolhead.wait_count == 0
    assert messages == ['Shake&Tune U1: T0 is active']


def test_nonzero_tool_uses_native_u1_selector_and_verifies() -> None:
    printer, toolhead, gcode = fixture(2)
    messages: list[str] = []
    select_tool_zero(printer, Gcmd(), messages.append)
    assert gcode.scripts == ['T0 A0']
    assert toolhead.wait_count == 1
    assert toolhead.get_extruder().get_name() == 'extruder'
    assert messages[-1] == 'Shake&Tune U1: T0 selected successfully'


def test_failed_selection_stops_calibration() -> None:
    printer, toolhead, gcode = fixture(3, switch_succeeds=False)
    try:
        select_tool_zero(printer, Gcmd(), lambda _message: None)
    except RuntimeError as exc:
        assert 'automatic selection failed' in str(exc)
    else:
        raise AssertionError('failed T0 selection did not stop calibration')
    assert gcode.scripts == ['T0 A0']
    assert toolhead.wait_count == 1
