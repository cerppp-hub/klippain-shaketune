from __future__ import annotations

import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from shaketune.helpers.accelerometer import Accelerometer


class PhysicalSensor:
    def __init__(self, name: str) -> None:
        self.name = name

    def start_internal_client(self):
        return object()


class SensorAccelerometerIdentify:
    name = 'e0_accelerometer'

    def __init__(self, identified=None) -> None:
        self.sensor_identified = identified


def test_existing_accelerometer_is_unchanged() -> None:
    sensor = PhysicalSensor('e0_lis2dw')
    assert Accelerometer.resolve_klipper_accelerometer(sensor) is sensor


def test_firmware_16_lis2dw_proxy_is_unwrapped() -> None:
    sensor = PhysicalSensor('e0_lis2dw')
    proxy = SensorAccelerometerIdentify(sensor)
    assert Accelerometer.resolve_klipper_accelerometer(proxy) is sensor


def test_firmware_16_sc7a20_proxy_is_unwrapped() -> None:
    sensor = PhysicalSensor('e0_sc7a20')
    proxy = SensorAccelerometerIdentify(sensor)
    assert Accelerometer.resolve_klipper_accelerometer(proxy) is sensor


def test_unidentified_proxy_reports_actionable_error() -> None:
    proxy = SensorAccelerometerIdentify()
    try:
        Accelerometer.resolve_klipper_accelerometer(proxy)
    except AttributeError as exc:
        assert "Accelerometer 'e0_accelerometer' has not identified" in str(exc)
        assert 'restart Klipper' in str(exc)
    else:
        raise AssertionError('unidentified firmware 1.6 proxy was accepted')
