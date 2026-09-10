from __future__ import annotations

import numpy as np

from shaketune.graph_creators import process_accelerometer_data_compat


class Firmware15ShaperCalibrate:
    def process_accelerometer_data(self, data):
        return data


class Firmware16ShaperCalibrate:
    def _array_from_raw(self, raw_values):
        rows = []
        for message in raw_values.msgs:
            for row in message['data']:
                if row[0] < raw_values.request_start_time:
                    continue
                if row[0] > raw_values.request_end_time:
                    break
                rows.append(row)
        del raw_values.msgs[:]
        return np.asarray(rows)

    def process_accelerometer_data(self, data):
        return self._array_from_raw(data)


class NamedArrayShaperCalibrate:
    def process_accelerometer_data(self, name, data):
        return name, data


def test_firmware_15_keeps_numpy_array_unchanged() -> None:
    samples = np.asarray([[1.0, 2.0, 3.0, 4.0]])
    result = process_accelerometer_data_compat(Firmware15ShaperCalibrate(), samples)
    assert result is samples


def test_firmware_16_wraps_numpy_array_as_raw_client() -> None:
    samples = np.asarray([[1.0, 2.0, 3.0, 4.0], [2.0, 3.0, 4.0, 5.0]])
    result = process_accelerometer_data_compat(Firmware16ShaperCalibrate(), samples)
    np.testing.assert_array_equal(result, samples)


def test_named_modern_api_keeps_name_and_numpy_array() -> None:
    samples = np.asarray([[1.0, 2.0, 3.0, 4.0]])
    name, result = process_accelerometer_data_compat(NamedArrayShaperCalibrate(), samples, name='x')
    assert name == 'x'
    assert result is samples
